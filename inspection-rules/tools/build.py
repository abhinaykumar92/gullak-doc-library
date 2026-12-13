#!/usr/bin/env python3
"""Check and build an inspection rulebook.

Usage: python3 inspection-rules/tools/build.py [rulebook_dir ...]
With no argument it builds every folder under inspection-rules/<risk>/<circular>/ that has a rulebook.yaml.

For each rulebook it:
  1. checks every rule and scenario has the required fields, unique IDs, known sources and fields,
     and that scenarios combine rules that exist;
  2. checks paragraph coverage: every numbered paragraph and first-level clause of the Direction text
     is cited by at least one rule or scenario, or is listed under no_test with a reason;
  3. writes rulebook.md (readable rulebook), indent.csv (what to call for from the bank, one row per field, database first) and
     coverage.csv (paragraph to rule map).
Exits with status 1 if any check fails.
"""
import csv
import re
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
RULE_FIELDS = ["id", "title", "paras", "rule", "applies_to", "test_type", "sources", "period", "test", "not_complied_if", "observation"]
SCEN_FIELDS = ["id", "title", "combines", "paras", "question", "sources", "period", "steps", "not_complied_if", "observation"]


def load(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def parse_paragraphs(text):
    """Return ordered list of coverage keys: '38', '41(1)', '4(2)' ... from the Direction text."""
    keys = []
    current = None
    started = False
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("Chapter I ") or line.startswith("Chapter I –"):
            started = True
        if not started:
            continue
        m = re.match(r"^(\d+)\.\s", line)
        if m:
            current = m.group(1)
            keys.append(current)
            continue
        m = re.match(r"^\((\d+[A-Z]?)\)\s", line)
        if m and current:
            key = f"{current}({m.group(1)})"
            if key not in keys:
                keys.append(key)
    # a paragraph that has clauses is covered through its clauses; drop the bare number in that case
    with_clauses = {k.split("(")[0] for k in keys if "(" in k}
    return [k for k in keys if "(" in k or k not in with_clauses]


def covers(ref, key):
    """True if a cited paragraph reference covers a coverage key."""
    ref = ref.strip()
    if ref == key:
        return True
    base = key.split("(")[0]
    if ref == base:                       # whole paragraph cited
        return True
    if ref.startswith(key + "("):         # a sub-clause of this clause is cited
        return True
    return False



def data_type(field, capture):
    if capture == "document":
        return "read from document"
    f = field.lower()
    if f.endswith("_date") or f in ("date", "txn_date", "issue_date", "paid_date"):
        return "date (DD-MM-YYYY)"
    if f.endswith("_time") or f == "capture_timestamp":
        return "time / timestamp"
    if f.endswith("_flag") or f in ("screening_done", "shell_bank_check", "crossed_account_payee", "sub_account_bo_identified"):
        return "Y / N"
    if f in ("amount", "balance", "sanction_amount", "hold_amount", "annual_income"):
        return "amount (₹)"
    if f in ("customers_screened", "hits"):
        return "number"
    if f.endswith("_id") or f.endswith("_no") or f in ("pan", "gstin", "utr", "msg_ref", "ckyc_identifier", "aadhaar_reference", "ovd_number_masked", "caf_no", "order_ref", "ack_no", "reference_no", "registration_no", "darpan_id", "branch_code", "product_code", "counterparty_ifsc"):
        return "identifier"
    return "text / code"


def extract_window(periods):
    """Widest data window the periods need, for the bank's extraction."""
    text = " ".join(p for p in periods if "no full extract" not in p).lower()
    if "5 years" in text:
        return "last 5 years"
    if "2 years" in text or "2 financial years" in text or "2 reporting years" in text:
        return "last 2 years, or the inspection period if longer"
    if "12 months" in text or "4 quarters" in text or "2 half-years" in text:
        return "last 12 months, or the inspection period if longer"
    if "period" in text or "since" in text or "during" in text or "after" in text:
        return "inspection period"
    return "as on the reference date"

def expand(text, book):
    return (text.replace("{MD2}", book["citation_amended"]).replace("{MD}", book["citation"])).strip()


def obs_items(obs):
    if isinstance(obs, dict):
        return list(obs.items())
    return [("", obs)]


def md_escape(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def build(folder: Path):
    errors = []
    head = load(folder / "rulebook.yaml")
    book = head["rulebook"]
    sources = load(folder / "sources.yaml")["sources"]
    chapters = []
    rules = OrderedDict()
    for path in sorted((folder / "rules").glob("*.yaml")):
        data = load(path)
        chapters.append((data["chapter"], [r["id"] for r in data["rules"]]))
        for r in data["rules"]:
            if r["id"] in rules:
                errors.append(f"duplicate rule id {r['id']}")
            rules[r["id"]] = r
    scenarios = OrderedDict((s["id"], s) for s in load(folder / "scenarios.yaml")["scenarios"])

    def check_sources(item):
        for s in item.get("sources", []):
            src = sources.get(s["src"])
            if not src:
                errors.append(f"{item['id']}: unknown source {s['src']}")
                continue
            unknown = [f for f in s.get("fields", []) if f not in src["base_fields"]]
            if unknown:
                errors.append(f"{item['id']}: fields not in {s['src']}: {unknown}")

    for r in rules.values():
        missing = [f for f in RULE_FIELDS if not r.get(f)]
        if missing:
            errors.append(f"{r['id']}: missing {missing}")
        check_sources(r)
        for _, text in obs_items(r.get("observation", "")):
            if "{MD" not in text:
                errors.append(f"{r['id']}: observation does not cite the Direction")
    for s in scenarios.values():
        missing = [f for f in SCEN_FIELDS if not s.get(f)]
        if missing:
            errors.append(f"{s['id']}: missing {missing}")
        check_sources(s)
        for rid in s.get("combines", []):
            if rid not in rules:
                errors.append(f"{s['id']}: combines unknown rule {rid}")
        if len(s.get("combines", [])) < 2:
            errors.append(f"{s['id']}: a scenario must combine at least two rules")

    # coverage
    text = (ROOT / book["source_text"]).read_text(encoding="utf-8")
    keys = parse_paragraphs(text)
    no_test = {str(k): v for k, v in head.get("no_test", {}).items()}
    coverage = []
    for key in keys:
        by = [r["id"] for r in rules.values() if any(covers(p, key) for p in r["paras"])]
        by += [s["id"] for s in scenarios.values() if any(covers(p, key) for p in s["paras"])]
        reason = next((v for k, v in no_test.items() if k == key or k == key.split("(")[0]), "")
        if not by and not reason:
            errors.append(f"coverage: paragraph {key} is not cited by any rule or scenario")
        coverage.append((key, by, reason))
    known = set(keys) | {k.split("(")[0] for k in keys}
    for item in list(rules.values()) + list(scenarios.values()):
        for p in item["paras"]:
            top = re.match(r"^(\d+)", p).group(1)
            if top not in known:
                errors.append(f"{item['id']}: cites paragraph {p} not found in the text")

    # indent: one row per field, database tables first, then documents
    use = defaultdict(lambda: {"fields": defaultdict(list), "fperiods": defaultdict(list), "periods": [], "rules": []})
    for item in list(rules.values()) + list(scenarios.values()):
        for s in item.get("sources", []):
            u = use[s["src"]]
            for fld in s.get("fields", []):
                u["fields"][fld].append(item["id"])
                if item["period"] not in u["fperiods"][fld]:
                    u["fperiods"][fld].append(item["period"])
            if item["period"] not in u["periods"]:
                u["periods"].append(item["period"])
            u["rules"].append(item["id"])
    for sid, src in sources.items():
        if src.get("capture") not in ("database", "document"):
            errors.append(f"{sid}: capture must be database or document")
        if src.get("capture") == "database" and not src.get("table"):
            errors.append(f"{sid}: a database source needs a table name")
    rank = {"DUMP": 0, "REG": 1, "INFO": 2}
    ordered = sorted([sid for sid in sources if sid in use and sources[sid]["capture"] == "database"],
                     key=lambda sid: rank.get(sources[sid]["type"], 3)) + \
              [sid for sid in sources if sid in use and sources[sid]["capture"] == "document"]
    with open(folder / "indent.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["capture", "table_or_document", "source_id", "field", "data_type", "used_by",
                     "extract_window", "periods_needed", "what_to_call_for", "bank_field_name", "captured_by_bank"])
        for sid in ordered:
            src, u = sources[sid], use[sid]
            where = src.get("table") or src["name"]
            for fld in [x for x in src["base_fields"] if x in u["fields"]]:
                w.writerow([src["capture"], where, sid, fld, data_type(fld, src["capture"]),
                            ", ".join(dict.fromkeys(u["fields"][fld])), extract_window(u["fperiods"][fld]), " | ".join(u["fperiods"][fld]), src["name"], "", ""])
    with open(folder / "coverage.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["paragraph", "covered_by", "no_test_reason"])
        for key, by, reason in coverage:
            w.writerow([key, ", ".join(by), reason])

    # readable rulebook
    md = book["md"]
    out = []
    out.append(f"# Inspection rulebook: {md['title']}\n")
    out.append(f"Risk area: **{book['risk']}** · Rulebook **{book['id']}** version {book['version']} · prepared {book['prepared']} · {book['status']}\n")
    out.append(f"Source: {md['title']}, {md['reference']}, dated {md['dated']}, updated as on {md['updated_as_on']}. "
               f"Amendments: {'; '.join(md['amendments'])}.\n")
    out.append(f"{len(rules)} rules (R-{book['id']}-nn) and {len(scenarios)} scenario-based rules (S-{book['id']}-nn). "
               f"Every paragraph of the Direction is cited by at least one of them, or listed at the end as carrying no testable requirement.\n")
    out.append("## How a rule becomes an observation\n")
    for i, step in enumerate(head["workflow"], 1):
        out.append(f"{i}. {step}")
    out.append("")
    out.append("Outcomes: " + "; ".join(f"**{k}** {v}" for k, v in head["outcomes"].items()) + ".\n")
    out.append("Conventions:\n")
    for k, v in head["conventions"].items():
        out.append(f"- **{k.replace('_', ' ').capitalize()}:** {v}")
    out.append("")
    out.append("## Rules\n")
    for chapter, ids in chapters:
        out.append(f"### Chapter {chapter}\n")
        for rid in ids:
            r = rules[rid]
            out.append(f"#### {rid} {r['title']}\n")
            out.append(f"- **Paragraphs:** {', '.join(r['paras'])}")
            out.append(f"- **Rule:** {r['rule'].strip()}")
            out.append(f"- **Applies to:** {r['applies_to']}")
            out.append(f"- **Test type:** {', '.join(r['test_type'])}")
            out.append(f"- **Period:** {r['period']}")
            if r.get("comparison"):
                out.append(f"- **Comparison:** {r['comparison']}")
            out.append("- **Evidence and fields:**")
            for s in r["sources"]:
                out.append(f"    - {s['src']} ({sources[s['src']]['type']}): {', '.join(s['fields'])}")
            out.append("- **Test:**")
            for line in r["test"].strip().splitlines():
                out.append(f"    {line.strip()}" if re.match(r"^\d+\.", line.strip()) else f"    {line.strip()}")
            out.append("- **Not complied if:** " + " ".join(r["not_complied_if"]))
            for label, text in obs_items(r["observation"]):
                tag = f" ({label.replace('_', ' ')})" if label else ""
                out.append(f"- **Observation{tag}:** {expand(text, book)}")
            out.append("")
    out.append("## Scenario-based rules\n")
    for sid, s in scenarios.items():
        out.append(f"#### {sid} {s['title']}\n")
        out.append(f"- **Combines:** {', '.join(s['combines'])} · **Paragraphs:** {', '.join(s['paras'])}")
        out.append(f"- **Question:** {s['question'].strip()}")
        out.append(f"- **Period:** {s['period']}")
        if s.get("comparison"):
            out.append(f"- **Comparison:** {s['comparison']}")
        out.append("- **Evidence and fields:**")
        for src in s["sources"]:
            out.append(f"    - {src['src']} ({sources[src['src']]['type']}): {', '.join(src['fields'])}")
        out.append("- **Steps:**")
        for line in s["steps"].strip().splitlines():
            out.append(f"    {line.strip()}")
        out.append("- **Not complied if:** " + " ".join(s["not_complied_if"]))
        out.append(f"- **Observation:** {expand(s['observation'], book)}")
        out.append("")
    out.append("## Indent: what to call for from the bank\n")
    out.append("Most evidence is called for as database extracts: one table per source, one row per record, with the "
               "listed fields as columns. Registers are captured the same way. Documents are called for only for what "
               "a bank does not keep in a database. indent.csv has one row per field, with its data type, the rules that "
               "use it, and two blank columns for the bank: its own field name, and whether it captures the field. "
               "A field the bank does not capture is tested from files or the physical register on a sample, or the "
               "dependent test is marked Not verified.\n")
    out.append("### A. Database tables\n")
    out.append("| Table | Source | Fields | Extract window | Used by |")
    out.append("| --- | --- | --- | --- | --- |")
    for sid in ordered:
        src, u = sources[sid], use[sid]
        if src["capture"] != "database":
            continue
        fields = [x for x in src["base_fields"] if x in u["fields"]]
        out.append(f"| {src['table']} | {sid}: {md_escape(src['name'])} | {', '.join(fields)} | {extract_window(u['periods'])} | {', '.join(dict.fromkeys(u['rules']))} |")
    out.append("")
    out.append("### B. Documents (only what is not in a database)\n")
    out.append("| Source | What to call for | What the inspector reads from it | Used by |")
    out.append("| --- | --- | --- | --- |")
    for sid in ordered:
        src, u = sources[sid], use[sid]
        if src["capture"] != "document":
            continue
        fields = [x for x in src["base_fields"] if x in u["fields"]]
        out.append(f"| {sid} | {md_escape(src['name'])} | {', '.join(fields)} | {', '.join(dict.fromkeys(u['rules']))} |")
    out.append("")
    out.append("## Paragraph coverage\n")
    out.append("| Paragraph | Rules and scenarios | No test, because |")
    out.append("| --- | --- | --- |")
    for key, by, reason in coverage:
        out.append(f"| {key} | {', '.join(by)} | {md_escape(reason)} |")
    (folder / "rulebook.md").write_text("\n".join(out) + "\n", encoding="utf-8")

    print(f"{folder.relative_to(ROOT)}: {len(rules)} rules, {len(scenarios)} scenarios, "
          f"{len(keys)} paragraph keys, {sum(1 for c in coverage if c[1])} cited, "
          f"{sum(1 for c in coverage if not c[1] and c[2])} no-test, {len(errors)} errors")
    for e in errors:
        print("  ERROR", e)
    return not errors


def main():
    folders = [Path(a).resolve() for a in sys.argv[1:]] or sorted(p.parent for p in (ROOT / "inspection-rules").glob("*/*/rulebook.yaml"))
    ok = all([build(f) for f in folders])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
