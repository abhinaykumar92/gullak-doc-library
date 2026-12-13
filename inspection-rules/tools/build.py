#!/usr/bin/env python3
"""Check and build an inspection rulebook.

Usage: python3 inspection-rules/tools/build.py [rulebook_dir ...]
With no argument it builds every folder under inspection-rules/<risk>/<circular>/ that has a rulebook.yaml.

For each rulebook it:
  1. checks every rule and scenario has the required fields, unique IDs, known sources and fields,
     and that scenarios combine rules that exist;
  2. checks paragraph coverage: every numbered paragraph and first-level clause of the Direction text
     is cited by at least one rule or scenario, or is listed under no_test with a reason;
     and, where the folder has a trace.yaml, checks every unit of the text (each sub-clause, item, proviso,
     explanation, illustration and table row) is tagged to a rule or scenario step that exists, or to a reason;
  3. writes rulebook.md (readable rulebook), indent.csv (what to call for from the bank, one row per field, database first) and
     coverage.csv (one row per unit with the steps that test it, or per paragraph where there is no trace.yaml).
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


ROMAN_RE = re.compile(r"^\((x{0,3}(?:ix|iv|v?i{0,3}))([a-z]?)\)\s")
ROMAN_VAL = {"i": 1, "v": 5, "x": 10}
def roman_int(s):
    total = 0
    for i, ch in enumerate(s):
        v = ROMAN_VAL[ch]
        total += -v if i + 1 < len(s) and ROMAN_VAL[s[i + 1]] > v else v
    return total

def parse_units(text):
    """Every numbered paragraph, clause, sub-clause, item, proviso, explanation, illustration and
    free-standing line of the Direction, keyed like 26(2)(xv), 22(6)[proviso1](ii), 41(3)(iv)[text1]."""
    out = []
    started = False
    para = l1 = l2 = l3 = None
    pctx = None; psaved = None; plast = None
    cnt = {}
    def base():
        b = pctx or (para + (f"({l1})" if l1 else ""))
        return b + (f"({l2})" if l2 else "") + (f"({l3})" if l3 else "")
    for raw in text.splitlines():
        ln = raw.strip()
        if not ln:
            continue
        if ln == "Introduction":
            started = "intro"; continue
        if started == "intro" and ln.startswith("Chapter I –"):
            started = True; continue
        if started is not True:
            continue
        if re.match(r"^\d+ (Inserted|Bank may review)", ln):
            break                                           # footnotes
        if re.match(r"^Chapter [IVX]+ ", ln) or (re.match(r"^[A-F](\.\d)? ?\.? ", ln) and len(ln) < 90 and not ln.endswith(".")):
            continue                                        # chapter and section headings
        if ln.startswith("(R Sathish)") or ln == "Chief General Manager":
            continue
        m = re.match(r"^(\d+)\.\s", ln)
        if m:
            para = m.group(1); l1 = l2 = l3 = None; pctx = None
            out.append((para, ln)); continue
        if para is None:
            continue
        m = re.match(r"^\((\d+[A-Z]?)\)\s", ln)
        if m:
            l1 = m.group(1); l2 = l3 = None; pctx = None
            out.append((f"{para}({l1})", ln)); continue
        m = ROMAN_RE.match(ln)
        if m and m.group(1) and l3 is not None and len(m.group(0).strip()) == 3 and ord(m.group(1)) == ord(l3) + 1:
            m = None                                        # (i) after (h), (v) after (u): a letter, not a numeral
        if m and m.group(1):
            num = m.group(1)
            if pctx and not ((plast is None and num == "i") or (plast and roman_int(num) == roman_int(plast) + 1)):
                pctx = None; l1, _ = psaved              # the proviso's list has ended
            if pctx:
                plast = num
            l2 = num + m.group(2); l3 = None
            out.append((base(), ln)); continue
        m = re.match(r"^\(([a-z])\)\s", ln)
        if m:
            l3 = m.group(1)
            out.append((base(), ln)); continue
        low = ln.lower()
        kind = "proviso" if low.startswith("provided") else "expl" if low.startswith("explanation") else "illus" if low.startswith("illustration") else "text"
        if pctx and kind in ("proviso", "expl"):
            pctx = None; l1, (l2, l3) = psaved[0], psaved[1]  # back to the level the proviso hangs on
        b = base()
        n = cnt.get((b, kind), 0) + 1; cnt[(b, kind)] = n
        out.append((f"{b}[{kind}{n}]", ln))
        if kind == "proviso" and ln.rstrip().endswith((",", ":")):
            psaved = (l1, (l2, l3)); pctx = f"{b}[{kind}{n}]"; l2 = l3 = None; plast = None
    return out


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



def within(unit, key):
    """True if unit is key itself or one of its sub-items (26(2)(xv) is within 26(2) and 26)."""
    return unit == key or (unit.startswith(key) and unit[len(key)] in "([")


def step_numbers(text):
    return {int(m.group(1)) for m in re.finditer(r"(?m)^\s*(\d+)\.\s", text or "")}


def trace_units(text, trace, no_test, rules, scenarios, errors):
    """Check that every unit of the Direction is tagged to a rule step, a scenario step, a no-test reason,
    or is a lead-in whose sub-items are all covered. Returns rows for coverage.csv."""
    units = parse_units(text)
    keys = [k for k, _ in units]
    keyset = set(keys)
    items = {**rules, **scenarios}
    explicit, inherited = {}, {}
    for raw, val in trace.items():
        raw = str(raw)
        star = raw.endswith("/*")
        key = raw[:-2] if star else raw
        if key not in keyset:
            errors.append(f"trace: {raw} is not a unit of the Direction text")
            continue
        if isinstance(val, str):
            if not (val == "lead-in" or val.startswith("no test:")):
                errors.append(f"trace: {raw}: value must be a list of steps, 'lead-in' or 'no test: <reason>'")
                continue
        else:
            for ref in val:
                m = re.match(r"^([RS]-[A-Z]+-\d+)\.(\d+)$", str(ref))
                if not m or m.group(1) not in items:
                    errors.append(f"trace: {raw}: unknown step {ref}")
                    continue
                item = items[m.group(1)]
                if int(m.group(2)) not in step_numbers(item.get("test") or item.get("steps")):
                    errors.append(f"trace: {raw}: {m.group(1)} has no step {m.group(2)}")
                if not any(within(key, p) or within(p, key) for p in item["paras"]):
                    errors.append(f"trace: {raw}: {m.group(1)} does not cite paragraph {key} or a part of it")
        (inherited if star else explicit)[key] = val
    status = {}
    def tag(u):
        if u in explicit:
            return explicit[u]
        for k in sorted(inherited, key=len, reverse=True):
            if within(u, k):
                return inherited[k]
        for k, reason in no_test.items():
            if within(u, k):
                return "no test: " + reason
        return None
    children = {k: [c for c in keys if c != k and within(c, k)] for k in keys}
    for k in keys:
        status[k] = tag(k)
    rows = []
    for k, line in units:
        t = status[k]
        para = re.match(r"^(\d+)(\(\d+[A-Z]?\))?", k).group(0)
        if t is None:
            errors.append(f"trace: unit {k} is not tagged to any rule step or no-test reason")
            rows.append([k, para, "", "NOT TAGGED", "", line[:200]])
        elif t == "lead-in":
            if not children[k]:
                errors.append(f"trace: {k} is marked lead-in but has no sub-items")
            elif any(status[c] is None for c in children[k]):
                pass                                    # the untagged child is reported on its own
            rows.append([k, para, "", "lead-in (tested through its sub-items)", "", line[:200]])
        elif isinstance(t, str):
            rows.append([k, para, "", "no test", t[len("no test:"):].strip(), line[:200]])
        else:
            rows.append([k, para, ", ".join(t), "tested", "", line[:200]])
    return rows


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
    trace_rows = []
    if (folder / "trace.yaml").exists():
        trace = load(folder / "trace.yaml").get("trace", {})
        trace_rows = trace_units(text, trace, no_test, rules, scenarios, errors)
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
    cited = {key: by for key, by, _ in coverage}
    with open(folder / "coverage.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if trace_rows:
            w.writerow(["unit", "paragraph", "tested_by_steps", "status", "no_test_reason", "rules_citing_paragraph", "text"])
            for unit, para, steps, st, reason, line in trace_rows:
                para_key = para if para in cited else para.split("(")[0]
                w.writerow([unit, para_key, steps, st, reason, ", ".join(cited.get(para_key, [])), line])
        else:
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
    if trace_rows:
        n = lambda st: sum(1 for r in trace_rows if r[3] == st)
        out.append("## Sub-item trace\n")
        out.append(f"The Direction text breaks into {len(trace_rows)} units: every paragraph, clause, sub-clause, item, proviso, "
                   f"explanation, illustration and table row. trace.yaml tags each unit to the rule or scenario step that tests it "
                   f"(for example R-{book['id']}-27.5 is step 5 of R-{book['id']}-27), or gives the reason it carries no testable "
                   f"requirement. The build fails on any untagged unit or any tag that points to a step that does not exist.\n")
        out.append(f"- Tested by a named step: {n('tested')}")
        out.append(f"- Lead-in text, tested through its sub-items: {sum(1 for r in trace_rows if r[3].startswith('lead-in'))}")
        out.append(f"- No testable requirement (definitions, options, explanations, repeal and savings): {n('no test')}")
        out.append("")
        out.append("coverage.csv lists every unit with its steps or reason.\n")
    out.append("## Paragraph coverage\n")
    out.append("| Paragraph | Rules and scenarios | No test, because |")
    out.append("| --- | --- | --- |")
    for key, by, reason in coverage:
        out.append(f"| {key} | {', '.join(by)} | {md_escape(reason)} |")
    (folder / "rulebook.md").write_text("\n".join(out) + "\n", encoding="utf-8")

    print(f"{folder.relative_to(ROOT)}: {len(rules)} rules, {len(scenarios)} scenarios, "
          f"{len(keys)} paragraph keys, {sum(1 for c in coverage if c[1])} cited, "
          f"{sum(1 for c in coverage if not c[1] and c[2])} no-test, "
          + (f"{len(trace_rows)} units traced ({sum(1 for r in trace_rows if r[3] == 'tested')} to steps), " if trace_rows else "")
          + f"{len(errors)} errors")
    for e in errors:
        print("  ERROR", e)
    return not errors


def main():
    folders = [Path(a).resolve() for a in sys.argv[1:]] or sorted(p.parent for p in (ROOT / "inspection-rules").glob("*/*/rulebook.yaml"))
    ok = all([build(f) for f in folders])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
