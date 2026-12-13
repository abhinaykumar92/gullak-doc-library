import json
import os
import re
import urllib.request
from datetime import datetime, timezone, timedelta
from io import BytesIO

UA = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"

try:
    from pypdf import PdfReader
except Exception:
    PdfReader = None

def clean_text(s: str) -> str:
    s = s.replace("\u2014", " - ").replace("\u2013", "-")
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

def fetch_pdf_chunks(doc: dict, group: str, max_pages: int = 18, max_chunks: int = 18):
    if not PdfReader:
        return []
    url = doc.get("mirror_pdf_url") or doc.get("official_url", "")
    if not url.lower().endswith(".pdf"):
        return []
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=8) as resp:
            raw = resp.read(6_000_000)
        reader = PdfReader(BytesIO(raw))
        chunks = []
        for page_idx, page in enumerate(reader.pages[:max_pages], start=1):
            txt = clean_text(page.extract_text() or "")
            if len(txt) < 120:
                continue
            # Split into ~500-char readable excerpts
            excerpt = txt[:650]
            if len(txt) > 650:
                cut = excerpt.rfind(". ")
                if cut > 300:
                    excerpt = excerpt[: cut + 1]
            chunks.append({
                "chunk_id": f"{doc['id']}#page-{page_idx}",
                "doc_id": doc["id"],
                "title": doc["title"],
                "category": doc["category"],
                "legal_group": group,
                "legal_status": doc["status"],
                "section": f"Original PDF (Page {page_idx})",
                "para_ref": f"Page {page_idx}",
                "text": excerpt,
                "official_url": doc["official_url"],
                "brief_id": doc.get("brief_id"),
            })
            if len(chunks) >= max_chunks:
                break
        return chunks
    except Exception:
        return []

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

    pdf_fetched_docs = 0
    for doc in catalog["documents"]:
        group = legal_group_for(doc)
        sname = shard_for(group)

        # 1. Core catalog summary chunk (always present for every single doc)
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

        # 4. Direct PDF page excerpts for high-value direct PDFs
        pdf_chunks = fetch_pdf_chunks(doc, group, max_pages=12, max_chunks=10)
        if pdf_chunks:
            pdf_fetched_docs += 1
            shards[sname].extend(pdf_chunks)

    ist = timezone(timedelta(hours=5, minutes=30))
    manifest = {
        "version": 1,
        "updated_at": datetime.now(ist).isoformat(timespec="seconds"),
        "total_documents": len(catalog["documents"]),
        "total_chunks": sum(len(v) for v in shards.values()),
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
