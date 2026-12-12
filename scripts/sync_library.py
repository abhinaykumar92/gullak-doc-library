#!/usr/bin/env python3
"""Daily collector for gullak-doc-library.

Checks official RBI (Master Directions, Notifications/Amendment Directions,
Committee Reports) and CERT-In RSS feeds, downloads newly published PDFs,
uploads them to the matching GitHub Release tag via `gh release upload`, and
updates `catalog.json` on `main`.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = os.environ.get("GITHUB_REPOSITORY", "abhinaykumar92/gullak-doc-library")
CATALOG_PATH = Path(__file__).resolve().parent.parent / "catalog.json"
USER_AGENT = "Mozilla/5.0 (compatible; GullakDocLibrary/1.0)"

FEEDS = [
    {
        "url": "https://rbi.org.in/notifications_rss.xml",
        "source": "Reserve Bank of India",
        "kind": "rbi_notifications",
    },
    {
        "url": "https://rbi.org.in/Publication_rss.xml",
        "source": "Reserve Bank of India",
        "kind": "rbi_publications",
    },
    {
        "url": "https://www.cert-in.org.in/s2cMainServlet?pageid=RSS&type=advisories",
        "source": "CERT-In (MeitY)",
        "kind": "certin_advisories",
    },
]


def fetch_bytes(url: str, timeout: int = 30) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def classify_rbi_item(title: str, kind: str) -> tuple[str, str] | None:
    low = title.lower()
    if kind == "rbi_notifications":
        if "amendment direction" in low or "amendment to the master direction" in low:
            status = "Draft amendment direction" if "draft" in low else "Binding amendment direction"
            return ("rbi-amendment-directions", status)
        if "master direction" in low:
            return ("rbi-master-directions", "Binding Master Direction")
        if "guidance" in low and ("ai" in low or "model risk" in low or "cyber" in low):
            return ("rbi-committee-reports", "Regulatory guidance")
        return None
    if kind == "rbi_publications":
        if any(k in low for k in ["committee", "working group", "report", "framework", "guidance"]):
            return ("rbi-committee-reports", "Committee report / publication")
        return None
    return None


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:64] or hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def find_pdf_url(page_url: str) -> str | None:
    if page_url.lower().endswith(".pdf"):
        return page_url
    try:
        html = fetch_bytes(page_url, timeout=20).decode("utf-8", errors="ignore")
    except Exception:
        return None
    matches = re.findall(r'https?://[^\s"\'<>]+\.pdf', html, flags=re.IGNORECASE)
    for m in matches:
        if "rbidocs.rbi.org.in" in m.lower() or "cert-in.org.in" in m.lower() or "dsci.in" in m.lower():
            return m
    return matches[0] if matches else None


def upload_pdf_to_release(tag: str, filename: str, pdf_bytes: bytes) -> str | None:
    with tempfile.TemporaryDirectory() as tmp:
        pdf_path = Path(tmp) / filename
        pdf_path.write_bytes(pdf_bytes)
        res = subprocess.run(
            ["gh", "release", "upload", tag, str(pdf_path), "--repo", REPO, "--clobber"],
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            print(f"Warning: failed to upload {filename} to {tag}: {res.stderr.strip()}")
            return None
    return f"https://github.com/{REPO}/releases/download/{tag}/{filename}"


def parse_rss_date(raw: str | None) -> str:
    if not raw:
        return dt.date.today().isoformat()
    for fmt in ("%a, %d %b %Y %H:%M:%S %Z", "%a, %d %b %Y %H:%M:%S %z", "%Y-%m-%d"):
        try:
            return dt.datetime.strptime(raw.strip(), fmt).date().isoformat()
        except ValueError:
            continue
    return dt.date.today().isoformat()


def main() -> None:
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    existing_urls = {d["official_url"] for d in catalog["documents"]}
    existing_ids = {d["id"] for d in catalog["documents"]}
    added = 0

    for feed in FEEDS:
        try:
            xml_bytes = fetch_bytes(feed["url"])
            root = ET.fromstring(xml_bytes)
        except Exception as exc:
            print(f"Skipping feed {feed['url']}: {exc}")
            continue

        for item in root.findall(".//item")[:40]:
            title = (item.findtext("title") or "").strip()
            link = (item.findtext("link") or "").strip()
            pub_date = parse_rss_date(item.findtext("pubDate"))
            if not title or not link or link in existing_urls:
                continue

            if feed["kind"] == "certin_advisories":
                cat, status = ("certin-advisories", "Cybersecurity advisory")
            else:
                classified = classify_rbi_item(title, feed["kind"])
                if not classified:
                    continue
                cat, status = classified

            doc_id = f"{cat.split('-')[0]}-{pub_date}-{slugify(title)[:36]}"
            if doc_id in existing_ids:
                continue

            mirror_url = None
            pdf_url = find_pdf_url(link)
            if pdf_url:
                try:
                    pdf_bytes = fetch_bytes(pdf_url, timeout=30)
                    if pdf_bytes.startswith(b"%PDF") and len(pdf_bytes) < 50 * 1024 * 1024:
                        mirror_url = upload_pdf_to_release(cat, f"{doc_id}.pdf", pdf_bytes)
                except Exception as exc:
                    print(f"PDF fetch skipped for {doc_id}: {exc}")

            catalog["documents"].append(
                {
                    "id": doc_id,
                    "title": title,
                    "reference_no": pub_date,
                    "date": pub_date,
                    "category": cat,
                    "issuer": feed["source"],
                    "status": status,
                    "applies_to": ["Regulated Entities"],
                    "summary": f"Official {status.lower()} published by {feed['source']} on {pub_date}.",
                    "official_url": link,
                    "mirror_pdf_url": mirror_url,
                    "brief_id": None,
                }
            )
            existing_urls.add(link)
            existing_ids.add(doc_id)
            added += 1

    if added > 0:
        catalog["documents"].sort(key=lambda d: d.get("date", ""), reverse=True)
        catalog["updated_at"] = dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).isoformat(timespec="seconds")
        CATALOG_PATH.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Added {added} new documents to catalog.json.")
    else:
        print("No new documents found.")


if __name__ == "__main__":
    main()
