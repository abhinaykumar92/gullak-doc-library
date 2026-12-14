#!/usr/bin/env python3
"""
Archive a public official PDF or HTML document requested via a GitHub Issue
labeled `archive-report` into abhinaykumar92/gullak-doc-library.

Zero Supabase Storage: saves searchable PDFs (< 18 MB for jsDelivr CDN) to
docs/pdf/<id>.pdf, extracts full text to docs/text/<id>.txt, and updates
catalog.json (and briefs/extended-briefs.json when brief_id matches).
"""

import datetime
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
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
MAX_CDN_BYTES = 18 * 1024 * 1024  # 18 MB safety ceiling under jsDelivr's 20 MB cap
UA = "Mozilla/5.0 (compatible; GullakDocLibraryBot/1.0; +https://gullak.co.in)"


def parse_issue_fields(issue_title: str, issue_body: str) -> dict:
    def extract(label: str) -> str:
        m = re.search(rf"-\s*\*\*{re.escape(label)}\*\*\s*:\s*(.+)", issue_body, re.I)
        return m.group(1).strip() if m else ""

    title = extract("Title") or re.sub(r"^\[Archive Report\]\s*", "", issue_title, flags=re.I).strip()
    url = extract("Official URL")
    if not url:
        m = re.search(r"https?://\S+", issue_body)
        url = m.group(0).rstrip(").,>") if m else ""
    category = extract("Category") or "policy-frameworks"
    brief_id = extract("Brief ID") or ""
    return {
        "title": title or "Archived Official Document",
        "url": url,
        "category": category,
        "brief_id": brief_id,
    }


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:64] or "archived-doc"


def download_bytes(url: str) -> tuple[bytes, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=45) as resp:
        return resp.read(), resp.headers.get("Content-Type", "")


def compress_pdf_for_cdn(src_pdf: str, dst_pdf: str) -> None:
    """Re-renders oversized PDFs cleanly at 115 DPI JPEG to fit under jsDelivr's 20 MB cap."""
    with tempfile.TemporaryDirectory() as tmpdir:
        prefix = os.path.join(tmpdir, "page")
        subprocess.run(
            ["pdftoppm", "-jpeg", "-jpegopt", "quality=70", "-r", "115", src_pdf, prefix],
            check=True,
        )
        imgs = sorted(
            os.path.join(tmpdir, f)
            for f in os.listdir(tmpdir)
            if f.endswith(".jpg")
        )
        if not imgs:
            raise RuntimeError("pdftoppm produced no images during PDF compression.")
        from PIL import Image

        c = rl_canvas.Canvas(dst_pdf)
        for img_path in imgs:
            with Image.open(img_path) as im:
                w_px, h_px = im.size
            w_pt = w_px * 72.0 / 115.0
            h_pt = h_px * 72.0 / 115.0
            c.setPageSize((w_pt, h_pt))
            c.drawImage(img_path, 0, 0, width=w_pt, height=h_pt)
            c.showPage()
        c.save()


def extract_pdf_text(pdf_path: str) -> tuple[str, int]:
    reader = PdfReader(pdf_path)
    chunks = []
    for i, page in enumerate(reader.pages, 1):
        txt = (page.extract_text() or "").strip()
        if txt:
            chunks.append(f"--- Page {i} ---\n{txt}")
    return "\n\n".join(chunks), len(reader.pages)


def build_pdf_from_html(title: str, url: str, html_bytes: bytes, dst_pdf: str) -> tuple[str, int]:
    soup = BeautifulSoup(html_bytes.decode("utf-8", errors="ignore"), "html.parser")
    for tag in soup(["script", "style", "nav", "header", "footer"]):
        tag.decompose()
    lines = [re.sub(r"\s+", " ", l).strip() for l in soup.get_text("\n").splitlines()]
    paras = [l for l in lines if len(l) > 20]

    navy = colors.HexColor("#14213D")
    gold = colors.HexColor("#B8963E")
    slate = colors.HexColor("#334155")
    muted = colors.HexColor("#64748B")
    light_bg = colors.HexColor("#F8FAFC")
    border = colors.HexColor("#CBD5E1")

    base = getSampleStyleSheet()
    kicker = ParagraphStyle("K", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=8, leading=11, textColor=gold, spaceAfter=3)
    h1 = ParagraphStyle("T", parent=base["Heading1"], fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=navy, spaceAfter=6)
    meta = ParagraphStyle("M", parent=base["Normal"], fontName="Helvetica", fontSize=8.5, leading=12, textColor=muted)
    body = ParagraphStyle("B", parent=base["Normal"], fontName="Helvetica", fontSize=9.5, leading=13.5, textColor=slate, spaceAfter=4)

    def clean(s: str) -> str:
        s = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", s)
        return escape(s)

    def on_page(cv, doc):
        cv.saveState()
        cv.setFont("Helvetica", 7.5)
        cv.setFillColor(muted)
        cv.drawString(18 * mm, 12 * mm, "Gullak Doc Library  |  Archived Official Web Source")
        cv.drawRightString(A4[0] - 18 * mm, 12 * mm, f"Page {doc.page}")
        cv.restoreState()

    doc = SimpleDocTemplate(dst_pdf, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=18 * mm, bottomMargin=20 * mm, title=title)
    tbl = Table(
        [
            [Paragraph("<b>Official URL</b>", meta), Paragraph(clean(url), meta)],
            [Paragraph("<b>Archived</b>", meta), Paragraph(datetime.date.today().isoformat(), meta)],
        ],
        colWidths=[26 * mm, 148 * mm],
    )
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), light_bg),
        ("BOX", (0, 0), (-1, -1), 0.5, border),
        ("INNERGRID", (0, 0), (-1, -1), 0.25, border),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story = [
        Paragraph("GULLAK DOC LIBRARY - ARCHIVED OFFICIAL WEB PAGE", kicker),
        Paragraph(clean(title), h1),
        tbl,
        Spacer(1, 4 * mm),
        HRFlowable(width="100%", thickness=1, color=gold, spaceAfter=4 * mm),
    ]
    for p in paras:
        safe = clean(p)
        for chunk in re.findall(r".{1,2200}(?:\s+|$)", safe):
            if chunk.strip():
                story.append(Paragraph(chunk.strip(), body))
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    _, pages = extract_pdf_text(dst_pdf)
    return "\n\n".join([title, url, ""] + paras), pages


def main() -> None:
    issue_title = os.environ.get("ISSUE_TITLE", "")
    issue_body = os.environ.get("ISSUE_BODY", "")
    fields = parse_issue_fields(issue_title, issue_body)

    if not fields["url"]:
        print("ERROR: No Official URL found in issue body.", file=sys.stderr)
        sys.exit(1)

    doc_id = fields["brief_id"] or slugify(fields["title"])
    os.makedirs("docs/pdf", exist_ok=True)
    os.makedirs("docs/text", exist_ok=True)
    pdf_rel = f"docs/pdf/{doc_id}.pdf"
    txt_rel = f"docs/text/{doc_id}.txt"

    fetch_url = fields["url"].replace("://m.rbi.org.in/", "://www.rbi.org.in/")
    raw, content_type = download_bytes(fetch_url)
    is_pdf = raw[:5] == b"%PDF-" or "application/pdf" in content_type.lower()

    if is_pdf:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tf:
            tf.write(raw)
            tmp_pdf = tf.name
        try:
            text_content, page_count = extract_pdf_text(tmp_pdf)
            if os.path.getsize(tmp_pdf) > MAX_CDN_BYTES:
                print(f"PDF is {os.path.getsize(tmp_pdf):,} bytes (>18 MB). Compressing for jsDelivr CDN...")
                compress_pdf_for_cdn(tmp_pdf, pdf_rel)
            else:
                with open(pdf_rel, "wb") as out_f:
                    out_f.write(raw)
        finally:
            if os.path.exists(tmp_pdf):
                os.remove(tmp_pdf)
    else:
        text_content, page_count = build_pdf_from_html(fields["title"], fields["url"], raw, pdf_rel)

    with open(txt_rel, "w", encoding="utf-8") as tf:
        tf.write(text_content)

    mirror_url = f"{CDN_BASE}/{pdf_rel}"
    size_bytes = os.path.getsize(pdf_rel)

    # Update catalog.json
    with open("catalog.json", encoding="utf-8") as f:
        catalog = json.load(f)

    existing = next(
        (
            d for d in catalog["documents"]
            if d.get("id") == doc_id
            or (fields["brief_id"] and d.get("brief_id") == fields["brief_id"])
            or d.get("official_url", "").rstrip("/").lower() == fields["url"].rstrip("/").lower()
        ),
        None,
    )
    if existing:
        existing["mirror_pdf_url"] = mirror_url
        existing["mirror_text_url"] = f"{CDN_BASE}/{txt_rel}"
        existing["pdf_size_bytes"] = size_bytes
        if fields["brief_id"] and not existing.get("brief_id"):
            existing["brief_id"] = fields["brief_id"]
    else:
        catalog["documents"].append({
            "id": doc_id,
            "brief_id": fields["brief_id"] or None,
            "title": fields["title"],
            "date": datetime.date.today().isoformat(),
            "category": fields["category"],
            "official_url": fields["url"],
            "mirror_pdf_url": mirror_url,
            "mirror_text_url": f"{CDN_BASE}/{txt_rel}",
            "pdf_size_bytes": size_bytes,
        })
        catalog["count"] = len(catalog["documents"])

    with open("catalog.json", "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2, ensure_ascii=False)
        f.write("\n")

    # Also update briefs/extended-briefs.json if matching brief_id exists
    ext_path = "briefs/extended-briefs.json"
    if fields["brief_id"] and os.path.exists(ext_path):
        with open(ext_path, encoding="utf-8") as f:
            ext = json.load(f)
        changed = False
        for b in ext.get("briefs", []):
            if b.get("id") == fields["brief_id"]:
                b["mirror_pdf_url"] = mirror_url
                changed = True
        if changed:
            with open(ext_path, "w", encoding="utf-8") as f:
                json.dump(ext, f, indent=2, ensure_ascii=False)
                f.write("\n")

    # Update search-index.json if present
    idx_path = "search-index.json"
    if os.path.exists(idx_path):
        with open(idx_path, encoding="utf-8") as f:
            idx = json.load(f)
        cleaned_txt = re.sub(r"--- Page \d+ ---", " ", text_content)
        cleaned_txt = re.sub(r"\s+", " ", cleaned_txt).strip()[:12000]
        entries = idx.get("entries", [])
        existing_idx = next((e for e in entries if e.get("id") == doc_id), None)
        if existing_idx:
            existing_idx["text"] = cleaned_txt
        else:
            entries.append({"id": doc_id, "text": cleaned_txt})
        idx["count"] = len(entries)
        idx["updated_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        with open(idx_path, "w", encoding="utf-8") as f:
            json.dump(idx, f, ensure_ascii=False, separators=(",", ":"))

    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a", encoding="utf-8") as out:
            out.write(f"doc_id={doc_id}\n")
            out.write(f"mirror_url={mirror_url}\n")
            out.write(f"size_kb={round(size_bytes / 1024, 1)}\n")
            out.write(f"page_count={page_count}\n")

    print(f"Archived {doc_id}: {mirror_url} ({size_bytes:,} bytes, {page_count} pages)")


if __name__ == "__main__":
    main()
