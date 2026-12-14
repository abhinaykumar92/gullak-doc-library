#!/usr/bin/env python3
"""
Batch-mirror all remaining unmirrored documents in catalog.json (zero Supabase),
update briefs/extended-briefs.json, and build a compact client-side search-index.json.
"""

import concurrent.futures
import datetime
import gzip
import json
import os
import re
import subprocess
import tempfile
import urllib.parse
from xml.sax.saxutils import escape

from bs4 import BeautifulSoup
from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

CDN_BASE = "https://cdn.jsdelivr.net/gh/abhinaykumar92/gullak-doc-library@main"
MAX_CDN_BYTES = 18 * 1024 * 1024
UA = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"

BOT_BLOCK_MARKERS = [
    "just a moment...",
    "enable javascript and cookies to continue",
    "attention required! | cloudflare",
    "access denied",
    "403 forbidden",
    "404 not found",
    "page not found",
    "request rejected",
    "incapsula incident",
    "akamai",
    "captcha",
    "select your preferred language to access the website",
]


def curl_fetch(url: str, timeout: int = 25) -> bytes:
    try:
        proc = subprocess.run(
            [
                "curl",
                "-sSL",
                "--max-time",
                str(timeout),
                "--max-filesize",
                "45000000",
                "-A",
                UA,
                "-H",
                "Accept: application/pdf,text/html,application/xhtml+xml;q=0.9,*/*;q=0.8",
                url,
            ],
            capture_output=True,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout:
            return proc.stdout
    except Exception:
        pass
    return b""


def extract_pdf_text(pdf_path: str) -> tuple[str, int]:
    reader = PdfReader(pdf_path)
    chunks = []
    for i, page in enumerate(reader.pages, 1):
        try:
            txt = (page.extract_text() or "").strip()
        except Exception:
            txt = ""
        if txt:
            chunks.append(f"--- Page {i} ---\n{txt}")
    return "\n\n".join(chunks), len(reader.pages)


def compress_pdf_for_cdn(src_pdf: str, dst_pdf: str) -> None:
    with tempfile.TemporaryDirectory() as tmpdir:
        prefix = os.path.join(tmpdir, "page")
        subprocess.run(
            ["pdftoppm", "-jpeg", "-jpegopt", "quality=65", "-r", "110", src_pdf, prefix],
            check=True,
            capture_output=True,
        )
        imgs = sorted(os.path.join(tmpdir, f) for f in os.listdir(tmpdir) if f.endswith(".jpg"))
        if not imgs:
            raise RuntimeError("pdftoppm produced no images")
        from PIL import Image

        c = rl_canvas.Canvas(dst_pdf)
        for img_path in imgs:
            with Image.open(img_path) as im:
                w_px, h_px = im.size
            w_pt = w_px * 72.0 / 110.0
            h_pt = h_px * 72.0 / 110.0
            c.setPageSize((w_pt, h_pt))
            c.drawImage(img_path, 0, 0, width=w_pt, height=h_pt)
            c.showPage()
        c.save()


def find_embedded_pdf_url(base_url: str, html_bytes: bytes) -> str | None:
    soup = BeautifulSoup(html_bytes.decode("utf-8", errors="ignore"), "html.parser")
    candidates = []
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        if ".pdf" not in href.lower():
            continue
        full = urllib.parse.urljoin(base_url, href)
        score = 0
        low = full.lower()
        if "rbidocs.rbi.org.in" in low:
            score += 5
        if "full" in low or "report" in low or "press" in low or "prid" in low or "noti" in low:
            score += 2
        if "hindi" in low or "_h.pdf" in low or "hin.pdf" in low:
            score -= 10
        candidates.append((score, full))
    if not candidates:
        return None
    candidates.sort(key=lambda x: x[0], reverse=True)
    return candidates[0][1]


def extract_clean_html_paragraphs(html_bytes: bytes) -> list[str]:
    text_raw = html_bytes.decode("utf-8", errors="ignore")
    low = text_raw.lower()
    for marker in BOT_BLOCK_MARKERS:
        if marker in low and len(text_raw) < 15000:
            return []
    soup = BeautifulSoup(text_raw, "html.parser")
    for tag in soup(["script", "style", "nav", "header", "footer", "noscript", "iframe"]):
        tag.decompose()
    lines = [re.sub(r"\s+", " ", l).strip() for l in soup.get_text("\n").splitlines()]
    paras = [l for l in lines if len(l) > 25]
    # Deduplicate consecutive identical lines
    deduped = []
    for p in paras:
        if not deduped or deduped[-1] != p:
            deduped.append(p)
    joined = " ".join(deduped).lower()
    if len(joined) < 400:
        return []
    for marker in BOT_BLOCK_MARKERS[:7]:
        if marker in joined[:600]:
            return []
    return deduped[:250]


def render_branded_pdf(
    dst_pdf: str,
    kicker_text: str,
    title: str,
    meta_rows: list[tuple[str, str]],
    sections: list[tuple[str | None, list[str]]],
    footer_label: str,
) -> int:
    navy = colors.HexColor("#14213D")
    gold = colors.HexColor("#B8963E")
    slate = colors.HexColor("#334155")
    muted = colors.HexColor("#64748B")
    light_bg = colors.HexColor("#F8FAFC")
    border = colors.HexColor("#CBD5E1")

    base = getSampleStyleSheet()
    kicker = ParagraphStyle("K", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=8, leading=11, textColor=gold, spaceAfter=3)
    h1 = ParagraphStyle("T", parent=base["Heading1"], fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=navy, spaceAfter=6)
    h2 = ParagraphStyle("H2", parent=base["Heading2"], fontName="Helvetica-Bold", fontSize=10.5, leading=14, textColor=navy, spaceBefore=8, spaceAfter=3)
    meta = ParagraphStyle("M", parent=base["Normal"], fontName="Helvetica", fontSize=8.5, leading=12, textColor=muted)
    body = ParagraphStyle("B", parent=base["Normal"], fontName="Helvetica", fontSize=9.5, leading=13.5, textColor=slate, spaceAfter=4)

    def clean(s: str) -> str:
        s = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(s))
        s = s.replace("\u2014", " - ").replace("\u2013", "-")
        return escape(s)

    def on_page(cv, doc):
        cv.saveState()
        cv.setFont("Helvetica", 7.5)
        cv.setFillColor(muted)
        cv.drawString(18 * mm, 12 * mm, footer_label)
        cv.drawRightString(A4[0] - 18 * mm, 12 * mm, f"Page {doc.page}")
        cv.restoreState()

    doc = SimpleDocTemplate(
        dst_pdf,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=20 * mm,
        title=title,
    )
    tbl_data = [[Paragraph(f"<b>{clean(k)}</b>", meta), Paragraph(clean(v), meta)] for k, v in meta_rows if v]
    tbl = Table(tbl_data, colWidths=[30 * mm, 144 * mm])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), light_bg),
                ("BOX", (0, 0), (-1, -1), 0.5, border),
                ("INNERGRID", (0, 0), (-1, -1), 0.25, border),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story = [
        Paragraph(clean(kicker_text), kicker),
        Paragraph(clean(title), h1),
        tbl,
        Spacer(1, 4 * mm),
        HRFlowable(width="100%", thickness=1, color=gold, spaceAfter=4 * mm),
    ]
    for sec_title, paras in sections:
        if sec_title:
            story.append(Paragraph(clean(sec_title), h2))
        for p in paras:
            safe = clean(p)
            for chunk in re.findall(r".{1,2000}(?:\s+|$)", safe):
                if chunk.strip():
                    story.append(Paragraph(chunk.strip(), body))
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    _, pages = extract_pdf_text(dst_pdf)
    return pages


def process_doc(doc: dict, sc_by_id: dict, ext_by_id: dict) -> dict:
    doc_id = doc["id"]
    url = doc.get("official_url", "")
    title = doc.get("title", doc_id)
    pdf_rel = f"docs/pdf/{doc_id}.pdf"
    txt_rel = f"docs/text/{doc_id}.txt"

    mode = "reference"
    text_content = ""

    fetch_url = url.replace("://m.rbi.org.in/", "://www.rbi.org.in/") if url else ""
    raw = curl_fetch(fetch_url) if fetch_url else b""

    # 1. Direct PDF?
    if raw[:5] == b"%PDF-":
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tf:
            tf.write(raw)
            tmp_pdf = tf.name
        try:
            text_content, _ = extract_pdf_text(tmp_pdf)
            if os.path.getsize(tmp_pdf) > MAX_CDN_BYTES:
                compress_pdf_for_cdn(tmp_pdf, pdf_rel)
                mode = "pdf_compressed"
            else:
                with open(pdf_rel, "wb") as out_f:
                    out_f.write(raw)
                mode = "pdf_verbatim"
        except Exception:
            mode = "reference"
        finally:
            if os.path.exists(tmp_pdf):
                os.remove(tmp_pdf)

    # 2. HTML page -> check embedded PDF first, then clean HTML text
    if mode == "reference" and raw:
        emb_pdf_url = find_embedded_pdf_url(url, raw)
        if emb_pdf_url:
            emb_raw = curl_fetch(emb_pdf_url, timeout=25)
            if emb_raw[:5] == b"%PDF-":
                with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tf:
                    tf.write(emb_raw)
                    tmp_pdf = tf.name
                try:
                    text_content, _ = extract_pdf_text(tmp_pdf)
                    if os.path.getsize(tmp_pdf) > MAX_CDN_BYTES:
                        compress_pdf_for_cdn(tmp_pdf, pdf_rel)
                        mode = "embedded_pdf_compressed"
                    else:
                        with open(pdf_rel, "wb") as out_f:
                            out_f.write(emb_raw)
                        mode = "embedded_pdf_verbatim"
                except Exception:
                    mode = "reference"
                finally:
                    if os.path.exists(tmp_pdf):
                        os.remove(tmp_pdf)

    if mode == "reference" and raw:
        paras = extract_clean_html_paragraphs(raw)
        if paras:
            meta_rows = [
                ("Issuer", doc.get("issuer", "")),
                ("Reference", doc.get("reference_no", "")),
                ("Date", doc.get("date", "")),
                ("Status", doc.get("status", "")),
                ("Official URL", url),
                ("Archived", datetime.date.today().isoformat()),
            ]
            render_branded_pdf(
                pdf_rel,
                "GULLAK DOC LIBRARY - ARCHIVED OFFICIAL WEB SOURCE",
                title,
                meta_rows,
                [("Archived Official Content", paras)],
                "Gullak Doc Library  |  Archived Official Web Source",
            )
            text_content = "\n\n".join([title, doc.get("summary", ""), url] + paras)
            mode = "html_archived"

    # 3. Fallback: Verified Gullak Offline Reference Sheet (for SC judgments / bot-blocked sites)
    if mode == "reference":
        meta_rows = [
            ("Issuer", doc.get("issuer", "")),
            ("Reference", doc.get("reference_no", "")),
            ("Date", doc.get("date", "")),
            ("Status", doc.get("status", "")),
            ("Applies To", ", ".join(doc.get("applies_to", []))),
            ("Official URL", url),
            ("Archived", datetime.date.today().isoformat()),
        ]
        sections = []
        text_parts = [title, doc.get("reference_no", ""), doc.get("issuer", ""), doc.get("summary", "")]

        if doc.get("summary"):
            sections.append(("Supervisory Summary", [doc["summary"]]))

        sc = sc_by_id.get(doc_id)
        if sc:
            if sc.get("verdict_line"):
                sections.append(("Verdict", [sc["verdict_line"]]))
                text_parts.append(sc["verdict_line"])
            if sc.get("dispute"):
                sections.append(("Dispute Background", [sc["dispute"]]))
                text_parts.append(sc["dispute"])
            if sc.get("legal_question"):
                sections.append(("Legal Question", [sc["legal_question"]]))
                text_parts.append(sc["legal_question"])
            if sc.get("court_held"):
                sections.append(("What the Supreme Court Held", [sc["court_held"]]))
                text_parts.append(sc["court_held"])
            if sc.get("ucb_impact"):
                sections.append(("Practical Impact for UCBs & Supervisors", [f"- {x}" for x in sc["ucb_impact"]]))
                text_parts.extend(sc["ucb_impact"])

        ext = ext_by_id.get(doc.get("brief_id") or doc_id)
        if ext:
            if ext.get("headline_summary"):
                sections.append(("Executive Overview", [ext["headline_summary"]]))
                text_parts.append(ext["headline_summary"])
            if ext.get("key_takeaways"):
                takeaways = [f"- {x}" for x in ext["key_takeaways"]]
                sections.append(("Key Findings & Regulatory Points", takeaways))
                text_parts.extend(ext["key_takeaways"])
            if ext.get("ucb_action_items"):
                actions = [f"- {x}" for x in ext["ucb_action_items"]]
                sections.append(("Supervisory & Bank Action Items", actions))
                text_parts.extend(ext["ucb_action_items"])

        sections.append(
            (
                "Source Verification Note",
                [
                    "This offline reference sheet was compiled from verified Gullak Doc Library metadata and structured briefs because the primary host restricts automated PDF retrieval. Use the Official URL above to open the live source directly."
                ],
            )
        )
        render_branded_pdf(
            pdf_rel,
            "GULLAK DOC LIBRARY - OFFLINE REFERENCE BRIEF",
            title,
            meta_rows,
            sections,
            "Gullak Doc Library  |  Offline Reference Brief",
        )
        text_content = "\n\n".join(p for p in text_parts if p)

    # Ensure docs/text/<id>.txt always exists with clean text
    if not text_content.strip():
        text_content = f"{title}\n{doc.get('summary', '')}\n{url}"
    with open(txt_rel, "w", encoding="utf-8") as tf:
        tf.write(text_content)

    size_bytes = os.path.getsize(pdf_rel)
    return {
        "id": doc_id,
        "mode": mode,
        "mirror_pdf_url": f"{CDN_BASE}/{pdf_rel}",
        "mirror_text_url": f"{CDN_BASE}/{txt_rel}",
        "pdf_size_bytes": size_bytes,
    }


def build_search_index(catalog: dict) -> dict:
    """Build compact full-text search index across all documents in catalog.json."""
    entries = []
    for doc in catalog["documents"]:
        doc_id = doc["id"]
        txt_path = f"docs/text/{doc_id}.txt"
        body = ""
        if os.path.exists(txt_path):
            with open(txt_path, encoding="utf-8", errors="ignore") as f:
                raw_txt = f.read()
            cleaned = re.sub(r"--- Page \d+ ---", " ", raw_txt)
            cleaned = re.sub(r"\s+", " ", cleaned).strip()
            body = cleaned[:12000]
        elif doc.get("summary"):
            body = doc["summary"]

        entries.append(
            {
                "id": doc_id,
                "text": body,
            }
        )
    return {
        "version": 1,
        "updated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "count": len(entries),
        "entries": entries,
    }


def main() -> None:
    os.makedirs("docs/pdf", exist_ok=True)
    os.makedirs("docs/text", exist_ok=True)

    with open("catalog.json", encoding="utf-8") as f:
        catalog = json.load(f)

    sc_by_id = {}
    if os.path.exists("cases/supreme-court-cases.json"):
        with open("cases/supreme-court-cases.json", encoding="utf-8") as f:
            sc_data = json.load(f)
        for c in sc_data.get("cases", []):
            sc_by_id[c["id"]] = c

    ext_by_id = {}
    ext_data = None
    if os.path.exists("briefs/extended-briefs.json"):
        with open("briefs/extended-briefs.json", encoding="utf-8") as f:
            ext_data = json.load(f)
        for b in ext_data.get("briefs", []):
            ext_by_id[b["id"]] = b

    missing = [d for d in catalog["documents"] if not d.get("mirror_pdf_url")]
    print(f"Processing {len(missing)} unmirrored documents...")

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(process_doc, d, sc_by_id, ext_by_id): d["id"] for d in missing}
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            results[res["id"]] = res
            print(f"  [{res['mode']:23s}] {res['id']} ({res['pdf_size_bytes']/1024:.1f} KB)")

    mode_counts = {}
    for d in catalog["documents"]:
        if d["id"] in results:
            r = results[d["id"]]
            d["mirror_pdf_url"] = r["mirror_pdf_url"]
            d["mirror_text_url"] = r["mirror_text_url"]
            d["pdf_size_bytes"] = r["pdf_size_bytes"]
            mode_counts[r["mode"]] = mode_counts.get(r["mode"], 0) + 1

    catalog["updated_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open("catalog.json", "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2, ensure_ascii=False)
        f.write("\n")

    # Sync mirror_pdf_url into briefs/extended-briefs.json
    if ext_data is not None:
        cat_by_id = {d["id"]: d for d in catalog["documents"]}
        cat_by_brief = {d["brief_id"]: d for d in catalog["documents"] if d.get("brief_id")}
        ext_updated = 0
        for b in ext_data.get("briefs", []):
            if not b.get("mirror_pdf_url"):
                match = cat_by_brief.get(b["id"]) or cat_by_id.get(b["id"])
                if match and match.get("mirror_pdf_url"):
                    b["mirror_pdf_url"] = match["mirror_pdf_url"]
                    ext_updated += 1
        with open("briefs/extended-briefs.json", "w", encoding="utf-8") as f:
            json.dump(ext_data, f, indent=2, ensure_ascii=False)
            f.write("\n")
        print(f"Updated {ext_updated} extended briefs with mirror_pdf_url.")

    # Build search-index.json
    index = build_search_index(catalog)
    index_bytes = json.dumps(index, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    with open("search-index.json", "wb") as f:
        f.write(index_bytes)
    gz_bytes = gzip.compress(index_bytes)
    print(f"\nMode breakdown: {mode_counts}")
    print(f"Mirrored total: {sum(1 for d in catalog['documents'] if d.get('mirror_pdf_url'))} / {len(catalog['documents'])}")
    print(f"search-index.json: {len(index_bytes)/1024:.1f} KB raw, {len(gz_bytes)/1024:.1f} KB gzipped ({index['count']} docs)")


if __name__ == "__main__":
    main()
