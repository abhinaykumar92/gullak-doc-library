import concurrent.futures
import html
import json
import os
import re
import urllib.request
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from io import BytesIO

UA = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"

try:
    from pypdf import PdfReader
except Exception:
    PdfReader = None

BOILERPLATE_SNIPPETS = (
    "skip to main content",
    "your money your right",
    "utkarsh 2029",
    "keep your banking safe",
    "to regulate the issue of bank notes",
    "screen reader access",
    "font size",
    "site map",
    "contact us",
    "disclaimer",
    "all rights reserved",
    "best viewed in",
    "last updated",
    "reserve bank of india - notifications",
    "master directions - reserve bank of india",
    "hindi",
    "search rbi",
)

CHAPTER_RE = re.compile(
    r"^(CHAPTER\s+[IVXLC0-9]+(?:\s*[-:–—.]\s*.*)?|PART\s+[A-Z0-9IVX]+(?:\s*[-:–—.]\s*.*)?|SECTION\s+[IVX0-9]+(?:\s*[-:–—.]\s*.*)?)$",
    re.I,
)
PARA_NUM_RE = re.compile(r"^(\d+(?:\.\d+){0,2})[\.\)]\s+(.+)$")


def clean_text(s: str) -> str:
    s = html.unescape(s)
    s = s.replace("\u2014", " - ").replace("\u2013", "-").replace("\u00a0", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def legal_group_for(doc: dict) -> str:
    cat = doc.get("category", "")
    doc_id = doc.get("id", "")
    if doc_id.startswith("sc-"):
        return "supreme-court"
    if cat in ("rbi-master-directions", "rbi-amendment-directions") or doc_id.startswith("statute-"):
        return "binding-law-rbi"
    if cat == "certin-advisories":
        return "certin-statutory"
    return "reports-global"


def shard_for(group: str) -> str:
    return {
        "binding-law-rbi": "shard-binding-law-rbi.json",
        "supreme-court": "shard-supreme-court.json",
        "certin-statutory": "shard-certin-statutory.json",
        "reports-global": "shard-reports-global.json",
    }[group]


class RbiHtmlBlockExtractor(HTMLParser):
    SKIP_TAGS = {"script", "style", "noscript", "select", "option", "nav", "header", "footer", "svg"}
    BLOCK_TAGS = {"p", "li", "h1", "h2", "h3", "h4", "h5", "tr", "div", "td"}

    def __init__(self):
        super().__init__()
        self.skip_depth = 0
        self.blocks = []
        self.buf = []

    def _flush(self):
        if self.buf:
            txt = clean_text(" ".join(self.buf))
            if txt:
                self.blocks.append(txt)
            self.buf = []

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t in self.SKIP_TAGS:
            self.skip_depth += 1
            return
        if self.skip_depth == 0 and t in self.BLOCK_TAGS:
            self._flush()

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in self.SKIP_TAGS:
            if self.skip_depth > 0:
                self.skip_depth -= 1
            return
        if self.skip_depth == 0 and t in self.BLOCK_TAGS:
            self._flush()

    def handle_data(self, data):
        if self.skip_depth == 0 and data.strip():
            self.buf.append(data)


def normalize_rbi_fetch_url(url: str) -> str:
    # m.rbi.org.in/scripts/... often returns an empty shell; www.rbi.org.in/Scripts/... serves full HTML
    if "rbi.org.in" not in url.lower():
        return url
    out = re.sub(r"^https?://m\.rbi\.org\.in/", "https://www.rbi.org.in/", url, flags=re.I)
    out = re.sub(r"/scripts/", "/Scripts/", out, flags=re.I)
    return out


def is_boilerplate(text: str) -> bool:
    low = text.lower()
    if any(b in low for b in BOILERPLATE_SNIPPETS):
        return True
    # Filter navigation/menu dumps
    if low.count("home") >= 2 or low.count("notifications") >= 3:
        return True
    return False


def trim_excerpt(text: str, limit: int = 560) -> str:
    if len(text) <= limit:
        return text
    cut = text[:limit].rfind(". ")
    if cut > int(limit * 0.55):
        return text[: cut + 1]
    return text[:limit].rstrip() + "..."


def fetch_rbi_html_clauses(doc: dict, group: str, max_chunks: int = 16) -> list:
    url = doc.get("official_url", "")
    if "rbi.org.in" not in url.lower():
        return []
    if url.lower().endswith(".pdf"):
        return []
    if not any(
        k in url.lower()
        for k in ("bs_viewmasdirections", "bs_circularindexdisplay", "notificationuser", "bs_pressreleasedisplay")
    ):
        return []

    fetch_url = normalize_rbi_fetch_url(url)
    try:
        req = urllib.request.Request(fetch_url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=14) as resp:
            raw_html = resp.read(2_500_000).decode("utf-8", errors="ignore")
    except Exception:
        return []

    parser = RbiHtmlBlockExtractor()
    parser.feed(raw_html)
    parser._flush()

    current_chapter = "Master Direction"
    candidates = []
    seen_texts = set()

    for idx, block in enumerate(parser.blocks):
        if is_boilerplate(block):
            continue
        if len(block) < 18:
            continue

        # Detect Chapter / Part headers
        if CHAPTER_RE.match(block) and len(block) <= 160:
            current_chapter = block[:120]
            continue
        if block.upper().startswith("CHAPTER ") and len(block) <= 140:
            current_chapter = block[:120]
            continue

        # Skip short lines or table-of-contents lines
        if len(block) < 95:
            continue
        if block.count("....") >= 1 or re.search(r"\bPage\s+\d+\b", block):
            continue

        m = PARA_NUM_RE.match(block)
        para_num = None
        if m:
            para_num = m.group(1)
            # Ignore stray years like "2025."
            if len(para_num) == 4 and para_num.isdigit() and int(para_num) > 1900:
                para_num = None

        dedup_key = block[:90].lower()
        if dedup_key in seen_texts:
            continue
        seen_texts.add(dedup_key)

        candidates.append((current_chapter, para_num, block))

    if not candidates:
        return []

    # Prioritize numbered clauses and evenly cover the document from start to end
    numbered = [c for c in candidates if c[1] is not None]
    pool = numbered if len(numbered) >= 5 else candidates

    PRIORITY_TERMS = (
        "board of management", "data leakage", "data protection", "confidentiality",
        "cyber", "incident", "outsourcing", "provisioning", "capital adequacy",
        "crar", "fraud", "pca", "ombudsman", "kyc", "aml", "liquidity", "exposure limit",
        "statutory audit", "internal audit", "business continuity", "vendor", "grievance",
    )
    if len(pool) > max_chunks:
        # First keep up to half the slots for high-value supervisory keyword clauses, then evenly sample the rest
        priority_idxs = [
            i for i, (_, _, txt) in enumerate(pool)
            if any(t in txt.lower() for t in PRIORITY_TERMS)
        ]
        chosen_idxs = set()
        if priority_idxs:
            p_limit = min(len(priority_idxs), max_chunks // 2)
            p_step = len(priority_idxs) / p_limit
            for k in range(p_limit):
                chosen_idxs.add(priority_idxs[int(k * p_step)])
        rem = max_chunks - len(chosen_idxs)
        if rem > 0:
            step = len(pool) / rem
            for k in range(rem):
                idx_c = int(k * step)
                while idx_c in chosen_idxs and idx_c + 1 < len(pool):
                    idx_c += 1
                chosen_idxs.add(idx_c)
        selected = [pool[i] for i in sorted(chosen_idxs)][:max_chunks]
    else:
        selected = pool

    chunks = []
    for c_idx, (chapter, para_num, text) in enumerate(selected, start=1):
        para_ref = f"Para {para_num}" if para_num else f"Clause {c_idx}"
        chunk_id = f"{doc['id']}#para-{para_num}" if para_num else f"{doc['id']}#clause-{c_idx}"
        # Avoid duplicate chunk_ids if same para number repeats across annexures
        if any(ch["chunk_id"] == chunk_id for ch in chunks):
            chunk_id = f"{chunk_id}-{c_idx}"
        chunks.append({
            "chunk_id": chunk_id,
            "doc_id": doc["id"],
            "title": doc["title"],
            "category": doc["category"],
            "legal_group": group,
            "legal_status": doc["status"],
            "section": chapter,
            "para_ref": para_ref,
            "text": trim_excerpt(text, 560),
            "official_url": doc["official_url"],
            "brief_id": doc.get("brief_id"),
        })
    return chunks


def fetch_pdf_chunks(doc: dict, group: str, max_pages: int = 12, max_chunks: int = 10) -> list:
    if not PdfReader:
        return []
    url = doc.get("mirror_pdf_url") or doc.get("official_url", "")
    if not url.lower().endswith(".pdf"):
        return []
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=10) as resp:
            raw = resp.read(6_000_000)
        reader = PdfReader(BytesIO(raw))
        chunks = []
        for page_idx, page in enumerate(reader.pages[:max_pages], start=1):
            txt = clean_text(page.extract_text() or "")
            if len(txt) < 120:
                continue
            chunks.append({
                "chunk_id": f"{doc['id']}#page-{page_idx}",
                "doc_id": doc["id"],
                "title": doc["title"],
                "category": doc["category"],
                "legal_group": group,
                "legal_status": doc["status"],
                "section": f"Original PDF (Page {page_idx})",
                "para_ref": f"Page {page_idx}",
                "text": trim_excerpt(txt, 600),
                "official_url": doc["official_url"],
                "brief_id": doc.get("brief_id"),
            })
            if len(chunks) >= max_chunks:
                break
        return chunks
    except Exception:
        return []


def fetch_remote_chunks_for_doc(doc: dict) -> tuple:
    group = legal_group_for(doc)
    cat = doc.get("category", "")
    if cat in ("rbi-master-directions", "rbi-amendment-directions"):
        max_c = 18 if cat == "rbi-master-directions" else 8
        html_chunks = fetch_rbi_html_clauses(doc, group, max_chunks=max_c)
        if html_chunks:
            return (doc["id"], "rbi_html", html_chunks)
    pdf_chunks = fetch_pdf_chunks(doc, group, max_pages=12, max_chunks=10)
    if pdf_chunks:
        return (doc["id"], "pdf", pdf_chunks)
    return (doc["id"], "none", [])


def main():
    with open("catalog.json", "r", encoding="utf-8") as f:
        catalog = json.load(f)
    with open("cases/supreme-court-cases.json", "r", encoding="utf-8") as f:
        sc_data = json.load(f)

    briefs_by_id = {}
    for briefs_path in ("../gullak-abhinay/src/data/reportBriefs.json", "briefs/extended-briefs.json"):
        if os.path.exists(briefs_path):
            with open(briefs_path, "r", encoding="utf-8") as f:
                bdata = json.load(f)
                for b in bdata.get("briefs", []):
                    briefs_by_id[b["id"]] = b

    sc_by_id = {c["id"]: c for c in sc_data.get("cases", [])}

    shards = {
        "shard-binding-law-rbi.json": [],
        "shard-supreme-court.json": [],
        "shard-certin-statutory.json": [],
        "shard-reports-global.json": [],
    }

    # Fetch remote HTML clauses and PDF excerpts concurrently
    remote_results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        futs = [pool.submit(fetch_remote_chunks_for_doc, doc) for doc in catalog["documents"]]
        for fut in concurrent.futures.as_completed(futs):
            doc_id, kind, chunks = fut.result()
            remote_results[doc_id] = (kind, chunks)

    pdf_fetched_docs = 0
    rbi_html_docs = 0
    rbi_html_chunks_total = 0

    for doc in catalog["documents"]:
        group = legal_group_for(doc)
        sname = shard_for(group)

        # 1. Core catalog summary chunk
        base_text = clean_text(
            f"{doc['title']}. Issued by {doc['issuer']} ({doc.get('reference_no', '')}, {doc['date']}). "
            f"Status: {doc['status']}. Applies to: {', '.join(doc.get('applies_to', []))}. {doc['summary']}"
        )
        shards[sname].append({
            "chunk_id": f"{doc['id']}#overview",
            "doc_id": doc["id"],
            "title": doc["title"],
            "category": doc["category"],
            "legal_group": group,
            "legal_status": doc["status"],
            "section": "Official Overview",
            "para_ref": doc.get("reference_no") or doc["date"],
            "text": base_text,
            "official_url": doc["official_url"],
            "brief_id": doc.get("brief_id"),
        })

        # 2. Supreme Court Case Card paragraphs
        if doc["id"] in sc_by_id:
            sc = sc_by_id[doc["id"]]
            for sec_name, para_ref, content in [
                ("The Dispute", sc["citation"], sc["dispute"]),
                ("Core Legal Question", sc["citation"], sc["legal_question"]),
                ("What the Court Held (Binding Ratio)", f"{sc['citation']} - Ratio", sc["court_held"]),
                ("Practical Impact on UCBs & Banks", f"{sc['citation']} - UCB Impact", " ".join(sc["ucb_impact"])),
            ]:
                shards[sname].append({
                    "chunk_id": f"{doc['id']}#{re.sub(r'[^a-z0-9]+', '-', sec_name.lower()).strip('-')}",
                    "doc_id": doc["id"],
                    "title": sc["full_title"],
                    "category": doc["category"],
                    "legal_group": group,
                    "legal_status": doc["status"],
                    "section": sec_name,
                    "para_ref": para_ref,
                    "text": clean_text(content),
                    "official_url": sc["official_url"],
                    "brief_id": None,
                })

        # 3. Linked Gullak detailed brief sections & bullets
        bid = doc.get("brief_id")
        if bid and bid in briefs_by_id:
            brief = briefs_by_id[bid]
            for s_idx, sec in enumerate(brief.get("sections", []), start=1):
                parts = [sec.get("lead", "")]
                parts.extend(sec.get("paragraphs", []) or [])
                for b in (sec.get("bullets", []) or []):
                    lbl = f"{b['label']}: " if b.get("label") else ""
                    parts.append(f"{lbl}{b.get('text', '')}")
                body = clean_text(" ".join(p for p in parts if p))
                if body:
                    shards[sname].append({
                        "chunk_id": f"{doc['id']}#sec-{s_idx}",
                        "doc_id": doc["id"],
                        "title": doc["title"],
                        "category": doc["category"],
                        "legal_group": group,
                        "legal_status": doc["status"],
                        "section": clean_text(sec.get("title", f"Section {s_idx}")),
                        "para_ref": sec.get("ref") or f"Section {s_idx}",
                        "text": body[:900],
                        "official_url": doc["official_url"],
                        "brief_id": bid,
                    })

        # 4. Remote RBI HTML clauses or PDF page excerpts
        kind, extra_chunks = remote_results.get(doc["id"], ("none", []))
        if kind == "rbi_html" and extra_chunks:
            rbi_html_docs += 1
            rbi_html_chunks_total += len(extra_chunks)
            shards[sname].extend(extra_chunks)
        elif kind == "pdf" and extra_chunks:
            pdf_fetched_docs += 1
            shards[sname].extend(extra_chunks)

    ist = timezone(timedelta(hours=5, minutes=30))
    manifest = {
        "version": 2,
        "updated_at": datetime.now(ist).isoformat(timespec="seconds"),
        "total_documents": len(catalog["documents"]),
        "total_chunks": sum(len(v) for v in shards.values()),
        "rbi_html_indexed_docs": rbi_html_docs,
        "rbi_html_chunks": rbi_html_chunks_total,
        "pdf_extracted_docs": pdf_fetched_docs,
        "shards": [],
    }

    for fname, chunks in shards.items():
        path = os.path.join("index", fname)
        payload = {"shard": fname, "count": len(chunks), "chunks": chunks}
        raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        with open(path, "w", encoding="utf-8") as f:
            f.write(raw)
        manifest["shards"].append({
            "file": f"index/{fname}",
            "count": len(chunks),
            "bytes": len(raw.encode("utf-8")),
        })

    with open("index/manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
