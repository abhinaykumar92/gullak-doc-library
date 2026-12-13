#!/usr/bin/env python3
"""Build the static RBI original texts library under docs/.

Fetches public RBI Master Directions, their separate amending Directions, and
the 2025 FREE-AI Committee Report directly from rbi.org.in. Cleans HTML without
changing RBI wording, splits each document into paragraph chunks, builds
BM25-weighted term shards under 150 KB each, and writes docs/manifest.json.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from bs4 import BeautifulSoup, NavigableString, Tag

REPO_ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = REPO_ROOT / "tools"
DOCS_DIR = REPO_ROOT / "docs"
SOURCES_PATH = TOOLS_DIR / "sources.json"

USER_AGENT = (
    "Mozilla/5.0 (compatible; Google-Agent; "
    "+https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"
)
PAGES_BASE = "https://abhinaykumar92.github.io/gullak-doc-library"

MAX_CHUNK_CHARS = 2000
CHUNKS_PER_FILE = 30
MAX_SHARD_BYTES = 145_000
MAX_MANIFEST_BYTES = 60_000
MAX_PDF_BYTES = 25 * 1024 * 1024
MAX_TOTAL_PDF_BYTES = 300 * 1024 * 1024

STOP_WORDS = {
    "the", "and", "for", "that", "with", "from", "this", "are", "was", "were",
    "been", "have", "has", "had", "not", "but", "its", "can", "may", "shall",
    "such", "any", "all", "into", "under", "upon", "which", "where", "when",
    "who", "whom", "whose", "than", "then", "also", "only", "other", "their",
    "there", "these", "those", "would", "should", "could", "will", "being",
    "each", "more", "most", "some", "over", "between", "through", "during",
    "before", "after", "above", "below", "about", "against", "within", "without",
    "per", "etc", "viz", "sub", "para", "paragraph", "section", "clause", "act",
    "of", "to", "in", "on", "at", "by", "as", "an", "or", "be", "is", "it",
    "no", "so", "if", "do", "up", "we", "he", "my", "us",
}

BLOCK_TAGS = {
    "p", "div", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6",
    "blockquote", "dt", "dd", "section", "article", "header", "footer",
    "table", "ul", "ol",
}

# Copied from gullak-abhinay/src/lib/ucbFactChecker.ts REGULATORY_ALIASES,
# mapped from Gullak Direction numbers to RBI document IDs.
REGULATORY_ALIASES = [
    {
        "name": "directors_governance",
        "terms": ["director", "directors", "relative", "relatives", "chairman", "board", "fit and proper", "ceo", "md", "tenure", "unsecured loans to directors"],
        "docIds": ["13028", "13032", "13025"],
        "boost": 4.0,
    },
    {
        "name": "saf_supervisory_action",
        "terms": ["saf", "supervisory action", "pca", "restriction", "curb"],
        "docIds": ["13610", "13030", "13203"],
        "boost": 4.0,
    },
    {
        "name": "capital_share_refund",
        "terms": ["crar", "capital", "tier 1", "tier 2", "tier 3", "tier 4", "share capital", "share refund", "refund", "capital adequacy"],
        "docIds": ["13030", "13015"],
        "boost": 4.0,
    },
    {
        "name": "dividend",
        "terms": ["dividend", "dividends", "payout", "profit appropriation", "declaration of dividends"],
        "docIds": ["13015", "13030"],
        "boost": 4.5,
    },
    {
        "name": "branch_licensing",
        "terms": ["branch", "atm", "extension counter", "ecba", "financially sound", "fswm", "licensing"],
        "docIds": ["13204", "13203", "13034"],
        "boost": 4.0,
    },
    {
        "name": "irac_stressed_assets",
        "terms": ["npa", "nnpa", "gnpa", "iracp", "provision", "provisioning", "restructuring", "sma", "moratorium", "asset classification"],
        "docIds": ["13019", "13018"],
        "boost": 4.0,
    },
    {
        "name": "single_group_exposure",
        "terms": ["single borrower", "group borrower", "exposure limit", "exposure ceiling", "sbl", "gbl", "concentration risk"],
        "docIds": ["13024"],
        "boost": 6.5,
    },
    {
        "name": "credit_gold_exposure",
        "terms": ["unsecured", "real estate", "housing", "builder", "gold", "gold loan", "ltv", "bullet", "loan to value"],
        "docIds": ["13028", "13024", "13025"],
        "boost": 4.0,
    },
    {
        "name": "kyc_aml",
        "terms": ["kyc", "ckycr", "str", "edd", "re-kyc", "rekyc", "re-verification", "periodicity", "periodic updation", "ucic", "aml", "pan", "form 60", "beneficial owner"],
        "docIds": ["13014"],
        "boost": 4.5,
    },
    {
        "name": "cyber_digital_payments",
        "terms": ["cyber", "cybersecurity", "vapt", "phishing", "dmarc", "tls", "digital payment", "upi", "card", "it risk"],
        "docIds": ["13616", "13615", "13027", "13034"],
        "boost": 4.0,
    },
    {
        "name": "fraud_risk",
        "terms": ["fraud", "fmr", "red flag", "embezzlement", "fraud classification", "fraud reporting"],
        "docIds": ["13614"],
        "boost": 4.5,
    },
    {
        "name": "crr_slr_investments",
        "terms": ["crr", "slr", "htm", "afs", "hft", "ifr", "investment fluctuation reserve", "investment", "g-sec", "inter-bank"],
        "docIds": ["13031", "13021"],
        "boost": 4.5,
    },
    {
        "name": "alm_deposits_rates",
        "terms": ["alm", "structural liquidity", "liquidity", "asset liability", "fd rate", "deposit rate", "bulk deposit", "interest rate"],
        "docIds": ["13020", "13029", "13022"],
        "boost": 4.5,
    },
    {
        "name": "concurrent_audit",
        "terms": ["concurrent audit", "concurrent"],
        "docIds": ["13617"],
        "boost": 6.5,
    },
    {
        "name": "audit_returns_cic",
        "terms": ["audit", "statutory audit", "internal audit", "return", "oss", "crilc", "cic", "cibil"],
        "docIds": ["13613", "13617", "13612", "13611", "13026"],
        "boost": 4.0,
    },
    {
        "name": "deaf_conduct",
        "terms": ["deaf", "unclaimed", "ombudsman", "complaint", "penal charge", "foreclosure"],
        "docIds": ["13011", "13013"],
        "boost": 3.5,
    },
    {
        "name": "priority_sector",
        "terms": ["psl", "priority sector", "weaker sections", "micro enterprises", "anbc"],
        "docIds": ["12799"],
        "boost": 4.5,
    },
    {
        "name": "free_ai_report",
        "terms": ["free-ai", "artificial intelligence", "sutra", "sutras", "generative ai", "model risk"],
        "docIds": ["free-ai-2025"],
        "boost": 4.5,
    },
]


def now_ist_iso() -> str:
    tz = dt.timezone(dt.timedelta(hours=5, minutes=30))
    return dt.datetime.now(tz).isoformat(timespec="seconds")


def curl_fetch(url: str, dest: Path, timeout: int = 30) -> tuple[int, int]:
    dest.parent.mkdir(parents=True, exist_ok=True)
    res = subprocess.run(
        [
            "curl", "-sS", "-L", "-m", str(timeout),
            "-w", "%{http_code}",
            "-A", USER_AGENT,
            url, "-o", str(dest),
        ],
        capture_output=True,
        text=True,
    )
    code_str = res.stdout.strip()
    code = int(code_str) if code_str.isdigit() else 0
    size = dest.stat().st_size if dest.exists() else 0
    return code, size


def node_to_text(node: Any) -> str:
    if isinstance(node, NavigableString):
        return str(node)
    if not isinstance(node, Tag):
        return ""
    name = node.name.lower()
    if name in ("script", "style", "noscript"):
        return ""
    if name == "br":
        return "\n"
    if name == "table" and not node.find("table"):
        rows = []
        for tr in node.find_all("tr"):
            cells = [
                re.sub(r"\s+", " ", td.get_text(" ", strip=True))
                for td in tr.find_all(["td", "th"])
            ]
            cells = [c for c in cells if c]
            if cells:
                rows.append("  ".join(cells))
        return "\n" + "\n".join(rows) + "\n"
    parts = [node_to_text(c) for c in node.children]
    joined = "".join(parts)
    if name in BLOCK_TAGS:
        return "\n" + joined + "\n"
    return joined


def extract_rbi_html(html: str, expected_title: str = "") -> dict[str, Any]:
    soup = BeautifulSoup(html, "html.parser")
    # Collect official RBI PDF links before decomposing anything
    pdf_url = None
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        if ".pdf" in href.lower() and "rbidocs.rbi.org.in" in href.lower():
            # Prefer main notification or publication report PDF over annexures
            if any(k in href.lower() for k in ["/notification/pdfs/", "/publicationreport/pdfs/"]):
                pdf_url = re.sub(r"(?<!:)//+", "/", href)
                break
            if pdf_url is None:
                pdf_url = re.sub(r"(?<!:)//+", "/", href)

    tables = soup.find_all("table", class_="tablebg")
    root = max(tables, key=lambda t: len(t.get_text(" ", strip=True))) if tables else soup.body
    raw = node_to_text(root)
    lines = [re.sub(r"[ \t\xa0]+", " ", ln).strip() for ln in raw.splitlines()]
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()

    # Strip leading PDF size marker like "( 773 kb )" or "2600 kb"
    text = re.sub(r"^(?:\(\s*)?\d[\d,\.]*\s*kb(?:\s*\))?\s*\n+", "", text, flags=re.I)

    # Trim trailing RBI page chrome
    for marker in ["\nShare this page", "\nTop\n", "\nPage Last Updated on", "\nRelated Links"]:
        idx = text.find(marker, min(1000, len(text)))
        if idx > 0:
            text = text[:idx].strip()
            break

    # Remove standalone "Previous Versions" link line near top
    text = re.sub(r"(?m)^Previous Versions\s*$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()

    # Extract RBI reference number
    ref = ""
    ref_m = re.search(
        r"\b(RBI/(?:DOR|DoR|DOS|DoS|DBR|FIDD|CO|20\d\d-\d\d)/[^\n]{2,60}|FI\.CO\.PSD\.[^\n]{2,60})",
        text[:2500],
    )
    if ref_m:
        ref = ref_m.group(1).strip()

    # Extract Updated as on date (or notification date)
    upd = ""
    upd_m = re.search(
        r"Updated as on\s+([A-Z][a-z]+\s+\d{1,2},\s+\d{4}|\d{1,2}\s+[A-Z][a-z]+\s+\d{4})",
        text[:3000],
        re.I,
    )
    if upd_m:
        upd = upd_m.group(1).strip()
    else:
        date_m = re.search(
            r"(?m)^(?:Date\s*:\s*)?((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},\s+20\d\d|\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+20\d\d)\s*$",
            text[:2500],
        )
        if date_m:
            upd = date_m.group(1).strip()

    # Extract title if not provided
    title = expected_title
    if not title:
        t_m = re.search(
            r"(Reserve Bank of India \([^\n]*?(?:Directions|Guidelines), 20\d\d[^\n]*)",
            text[:2000],
        )
        if t_m:
            title = re.sub(r"\s*\(Updated as on [^)]+\)", "", t_m.group(1)).strip()
        else:
            first_lines = [ln for ln in text.splitlines() if len(ln) > 15]
            title = first_lines[0][:200] if first_lines else ""

    return {
        "title": title,
        "ref": ref,
        "updatedAsOn": upd,
        "text": text,
        "rbiPdfUrl": pdf_url,
    }


def split_long_text(text: str, limit: int = MAX_CHUNK_CHARS) -> list[str]:
    if len(text) <= limit:
        return [text]
    parts: list[str] = []
    remaining = text
    while len(remaining) > limit:
        window = remaining[:limit]
        cut = max(window.rfind("\n\n"), window.rfind("\n"), window.rfind(". "))
        if cut < int(limit * 0.4):
            cut = window.rfind(" ")
        if cut <= 0:
            cut = limit
        else:
            cut += 1 if remaining[cut : cut + 2] == ". " else 0
        parts.append(remaining[:cut].strip())
        remaining = remaining[cut:].strip()
    if remaining:
        parts.append(remaining)
    return parts


def find_body_start(lines: list[str]) -> tuple[int, list[str]]:
    """Skip Table of Contents lines if present and return (body_start_idx, toc_lines)."""
    toc_idx = -1
    for i, ln in enumerate(lines[:120]):
        if re.match(r"^(?:Table of Contents|Contents)\s*$", ln, re.I):
            toc_idx = i
            break
    if toc_idx == -1:
        return 0, []

    # Find where body begins after TOC: first numbered paragraph ("1. ") or
    # repeated "Introduction" / "Chapter I" / "Letter of Transmittal"
    seen_headings: set[str] = set()
    toc_lines: list[str] = []
    for i in range(toc_idx + 1, min(len(lines), toc_idx + 400)):
        ln = lines[i].strip()
        if not ln:
            continue
        norm = re.sub(r"\s+", " ", ln).lower()
        # A numbered body paragraph with real sentence text (>45 chars) starts the body
        if re.match(r"^1\.\s+.{35,}", ln) and i > toc_idx + 5:
            return i, toc_lines
        if norm in seen_headings and (
            norm.startswith("chapter ")
            or norm == "introduction"
            or norm.startswith("letter of transmittal")
            or norm.startswith("part ")
            or norm.startswith("section ")
        ):
            return i, toc_lines
        seen_headings.add(norm)
        toc_lines.append(ln)
    return 0, toc_lines


def strip_footnote_marks(lines: list[str]) -> tuple[list[str], list[list[str]]]:
    """Remove RBI footnote markers (<digits>[ ... ]) that open at line start.

    Returns (cleaned_lines, line_footnotes) where line_footnotes[i] lists the
    active footnote numbers for cleaned_lines[i]. All RBI words stay intact.
    """
    cleaned: list[str] = []
    line_fns: list[list[str]] = []
    # Each stack item is [footnote_number, bracket_depth].
    stack: list[list[Any]] = []

    for raw_ln in lines:
        s = raw_ln.strip()
        if not s:
            cleaned.append("")
            line_fns.append([])
            continue

        m = re.match(r"^(\d+)\[(.*)$", s)
        if m:
            stack.append([m.group(1), 1])
            s = m.group(2)

        active_on_line = [frame[0] for frame in stack]
        if stack:
            out_chars: list[str] = []
            for ch in s:
                if ch == "[":
                    stack[-1][1] += 1
                    out_chars.append(ch)
                elif ch == "]":
                    stack[-1][1] -= 1
                    if stack[-1][1] == 0:
                        stack.pop()
                    else:
                        out_chars.append(ch)
                else:
                    out_chars.append(ch)
            s = "".join(out_chars).strip()

        cleaned.append(s)
        line_fns.append(active_on_line if s else [])

    return cleaned, line_fns


def chunk_direction(doc_id: str, text: str) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    raw_lines = text.splitlines()
    lines, line_fns = strip_footnote_marks(raw_lines)
    body_start, toc_lines = find_body_start(lines)

    chapter = ""
    heading = ""
    raw_paras: list[dict[str, Any]] = []
    cur_para: str | None = None
    cur_chapter = ""
    cur_heading = ""
    cur_buf: list[str] = []
    cur_fns: list[str] = []

    para_re = re.compile(r"^(\d+[A-Z]{0,2}(?:\([a-z0-9ivx]+\))*)\.(?:\s+(.*))?$")
    sec_re = re.compile(r"^(\d+\.\d+(?:\.\d+)?)\s+(.+)$")
    chap_re = re.compile(r"^(?:CHAPTER|Chapter|PART|Part|ANNEX(?:URE)?|Annex(?:ure)?|Schedule|SCHEDULE|Appendix|APPENDIX)\b.*")
    subhead_re = re.compile(r"^(?:[A-Z]\.\s+\S.{2,120}|[IVX]+\.\s+\S.{2,120})$")

    def add_fns(fns: list[str]) -> None:
        for fn in fns:
            if fn not in cur_fns:
                cur_fns.append(fn)

    def flush() -> None:
        nonlocal cur_buf, cur_fns
        if not cur_buf:
            cur_fns = []
            return
        body = "\n".join(cur_buf).strip()
        if body:
            raw_paras.append({
                "para": cur_para if cur_para is not None else "0",
                "chapter": cur_chapter,
                "heading": cur_heading,
                "text": body,
                "footnote": ",".join(cur_fns) if cur_fns else None,
            })
        cur_buf = []
        cur_fns = []

    # Keep preamble lines before body_start (title/ref/date) only if no body paragraphs exist
    for i in range(body_start, len(lines)):
        ln = lines[i].strip()
        fns = line_fns[i]
        if not ln:
            continue
        if chap_re.match(ln) and len(ln) <= 160:
            flush()
            chapter = ln
            heading = ""
            cur_para = None
            cur_chapter = chapter
            cur_heading = heading
            continue
        if subhead_re.match(ln) and not ln.endswith("."):
            flush()
            heading = ln
            cur_para = None
            cur_chapter = chapter
            cur_heading = heading
            continue

        m = para_re.match(ln)
        if m:
            flush()
            cur_para = m.group(1)
            cur_chapter = chapter
            cur_heading = heading
            cur_buf = [ln]
            add_fns(fns)
            continue

        ms = sec_re.match(ln)
        if ms and len(ln) <= 160 and not cur_para:
            flush()
            cur_para = ms.group(1)
            cur_chapter = chapter
            cur_heading = heading
            cur_buf = [ln]
            add_fns(fns)
            continue

        if cur_para is None:
            cur_para = "0"
            cur_chapter = chapter
            cur_heading = heading or "Introduction"
        cur_buf.append(ln)
        add_fns(fns)

    flush()

    if not raw_paras:
        raw_paras = [{"para": "0", "chapter": "", "heading": "", "text": text.strip(), "footnote": None}]

    # Build final chunks with 2000-char cap
    chunks: list[dict[str, Any]] = []
    seen_ids: Counter[str] = Counter()
    for item in raw_paras:
        parts = split_long_text(item["text"], MAX_CHUNK_CHARS)
        is_split = len(parts) > 1
        base_para = item["para"]
        seen_ids[base_para] += 1
        occ = seen_ids[base_para]
        para_key = base_para if occ == 1 else f"{base_para}~{occ}"
        for idx_p, part_txt in enumerate(parts, 1):
            cid = f"{doc_id}:{para_key}" if not is_split else f"{doc_id}:{para_key}#{idx_p}"
            ch: dict[str, Any] = {
                "id": cid,
                "docId": doc_id,
                "para": base_para,
                "chapter": item["chapter"],
                "heading": item["heading"],
                "text": part_txt,
            }
            if item.get("footnote"):
                ch["footnote"] = item["footnote"]
            if is_split:
                ch["split"] = True
                ch["part"] = idx_p
                ch["parts"] = len(parts)
            chunks.append(ch)

    # Coverage analysis: check numeric paragraph sequence vs gaps
    top_nums: list[int] = []
    for item in raw_paras:
        m_num = re.match(r"^(\d+)", item["para"])
        if m_num:
            n = int(m_num.group(1))
            if n > 0:
                top_nums.append(n)
    unique_nums = sorted(set(top_nums))
    max_num = max(unique_nums) if unique_nums else 0
    # Only report gaps if the document uses sequential numbering up to <= 500
    missing: list[int] = []
    if 1 in unique_nums and max_num <= 500:
        num_set = set(unique_nums)
        missing = [n for n in range(1, max_num + 1) if n not in num_set]

    toc_chapters = [ln for ln in toc_lines if re.match(r"^(?:Chapter|CHAPTER|Part|PART|Section|SECTION)\b", ln)]
    coverage = {
        "tocLines": len(toc_lines),
        "tocChapters": len(toc_chapters),
        "numberedParas": len(unique_nums),
        "maxParaNum": max_num,
        "missingParaNums": missing[:25],
        "missingCount": len(missing),
        "totalChunks": len(chunks),
    }
    return chunks, coverage


def chunk_free_ai(doc_id: str, text: str, has_pages: bool = False) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Chunk FREE-AI report by numbered Recommendation, Sutra, section, and paragraph."""
    pages = text.split("\f") if has_pages else [text]
    chapter = ""
    heading = ""
    raw_items: list[dict[str, Any]] = []

    rec_re = re.compile(r"^(Recommendation\s+\d+)\b[:\.\-\s]*(.*)$", re.I)
    sutra_re = re.compile(r"^(Sutra\s+\d+)\b[:\.\-\s]*(.*)$", re.I)
    sec_re = re.compile(r"^(\d+\.\d+(?:\.\d+)?)\s+(.+)$")
    chap_re = re.compile(r"^(Chapter\s+\d+|Executive Summary|Annexure\s+[IVX]+|Summary of Sutras|Glossary|References)\b.*", re.I)

    # Skip TOC on page 1 / start of HTML
    started = False
    cur_para = "0"
    cur_chap = ""
    cur_head = ""
    cur_page = 1 if has_pages else None
    cur_buf: list[str] = []

    def flush() -> None:
        nonlocal cur_buf
        if not cur_buf:
            return
        body = "\n".join(cur_buf).strip()
        if body:
            raw_items.append({
                "para": cur_para,
                "chapter": cur_chap,
                "heading": cur_head,
                "page": cur_page,
                "text": body,
            })
        cur_buf = []

    seen_toc_markers = 0
    for p_idx, page_txt in enumerate(pages, 1):
        for raw_ln in page_txt.splitlines():
            ln = raw_ln.strip()
            if not ln:
                continue
            if not started:
                if re.match(r"^Table of Contents$", ln, re.I):
                    seen_toc_markers += 1
                    continue
                if seen_toc_markers > 0 and re.match(r"^Letter of Transmittal$", ln, re.I):
                    seen_toc_markers += 1
                    if seen_toc_markers >= 3:
                        started = True
                    continue
                if seen_toc_markers == 0 and re.match(r"^Executive Summary$", ln, re.I):
                    started = True
                elif seen_toc_markers >= 2 and re.match(r"^(?:Letter of Transmittal|Executive Summary|Chapter 1)\b", ln, re.I) and len(ln) < 90:
                    # second time seeing these starts body
                    started = True
                else:
                    if seen_toc_markers == 0:
                        started = True
                    else:
                        continue

            mr = rec_re.match(ln)
            if mr:
                flush()
                cur_para = mr.group(1)
                cur_chap = chapter
                cur_head = ln[:140]
                cur_page = p_idx if has_pages else None
                cur_buf = [ln]
                continue

            msu = sutra_re.match(ln)
            if msu:
                flush()
                cur_para = msu.group(1)
                cur_chap = chapter
                cur_head = ln[:140]
                cur_page = p_idx if has_pages else None
                cur_buf = [ln]
                continue

            mc = chap_re.match(ln)
            if mc and len(ln) <= 140:
                flush()
                chapter = ln
                heading = ""
                cur_para = mc.group(1)
                cur_chap = chapter
                cur_head = ""
                cur_page = p_idx if has_pages else None
                cur_buf = [ln]
                continue

            ms = sec_re.match(ln)
            if ms and len(ln) <= 150:
                flush()
                heading = ln
                cur_para = ms.group(1)
                cur_chap = chapter
                cur_head = heading
                cur_page = p_idx if has_pages else None
                cur_buf = [ln]
                continue

            cur_buf.append(ln)
            if len("\n".join(cur_buf)) >= 1600:
                flush()
                cur_chap = chapter
                cur_head = heading
                cur_page = p_idx if has_pages else None

    flush()

    chunks: list[dict[str, Any]] = []
    seen_ids: Counter[str] = Counter()
    for item in raw_items:
        parts = split_long_text(item["text"], MAX_CHUNK_CHARS)
        is_split = len(parts) > 1
        base_para = item["para"]
        seen_ids[base_para] += 1
        occ = seen_ids[base_para]
        para_key = base_para if occ == 1 else f"{base_para}~{occ}"
        for idx_p, part_txt in enumerate(parts, 1):
            cid = f"{doc_id}:{para_key}" if not is_split else f"{doc_id}:{para_key}#{idx_p}"
            ch: dict[str, Any] = {
                "id": cid,
                "docId": doc_id,
                "para": base_para,
                "chapter": item["chapter"],
                "heading": item["heading"],
                "page": item["page"],
                "text": part_txt,
            }
            if is_split:
                ch["split"] = True
                ch["part"] = idx_p
                ch["parts"] = len(parts)
            chunks.append(ch)

    recs = sorted({c["para"] for c in chunks if c["para"].lower().startswith("recommendation ")})
    sutras = sorted({c["para"] for c in chunks if c["para"].lower().startswith("sutra ")})
    coverage = {
        "recommendationsFound": len(recs),
        "sutrasFound": len(sutras),
        "totalChunks": len(chunks),
        "hasPdfPages": has_pages,
    }
    return chunks, coverage



def split_inline_faq_line(ln: str) -> list[str]:
    """Split a collapsed single-line RBI FAQ into one line per sequential question."""
    positions: list[tuple[int, int]] = []
    search_from = 0
    expected = 1
    bad_prev = re.compile(
        r"^(?:para|paragraph|section|clause|rule|nos?|sr|sl|annex|chapter|part|item|point|question|q)\.?$"
        r"|^(?:dated|january|february|march|april|may|june|july|august|september|october|november|december)$",
        re.I,
    )
    while expected <= 250:
        pat = re.compile(rf'(?:^|(?<=\s)){expected}\.\s+(?=[A-Z"\u201c\u2018(])')
        found = None
        for m in pat.finditer(ln, search_from):
            prefix = ln[max(0, m.start() - 25) : m.start()].strip()
            last_word = prefix.split()[-1] if prefix.split() else ""
            if bad_prev.match(last_word):
                continue
            found = m
            break
        if found is None:
            break
        positions.append((found.start(), expected))
        search_from = found.end()
        expected += 1
    if len(positions) < 2:
        return [ln]
    out: list[str] = []
    if positions[0][0] > 0:
        lead = ln[: positions[0][0]].strip()
        if lead:
            out.append(lead)
    for idx, (pos, _) in enumerate(positions):
        end = positions[idx + 1][0] if idx + 1 < len(positions) else len(ln)
        seg = ln[pos:end].strip()
        if seg:
            out.append(seg)
    return out


def chunk_faq(doc_id: str, text: str, has_pages: bool = False) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Chunk an RBI FAQ document by question number (Q1, Q.1, Query 1, or 1.)."""
    pages = text.split("\f") if has_pages else [text]
    q_re = re.compile(r"^(?:Q\.?\s*(\d+)|Query\s+(\d+)|(\d+)\.)\s*(.*)$", re.I)
    sec_re = re.compile(r"^[A-Z]\.\s+\S.{2,120}$")

    raw_items: list[dict[str, Any]] = []
    cur_q = "0"
    cur_sec = ""
    cur_page = 1 if has_pages else None
    cur_buf: list[str] = []

    def flush() -> None:
        nonlocal cur_buf
        if not cur_buf:
            return
        body = "\n".join(cur_buf).strip()
        if body:
            raw_items.append({
                "para": cur_q,
                "chapter": cur_sec,
                "heading": cur_buf[0][:140],
                "page": cur_page,
                "text": body,
            })
        cur_buf = []

    for p_idx, ptxt in enumerate(pages, 1):
        expanded_lines: list[str] = []
        for raw_ln in ptxt.splitlines():
            s = raw_ln.strip()
            if not s:
                continue
            expanded_lines.extend(split_inline_faq_line(s))
        for ln in expanded_lines:
            if sec_re.match(ln) and not ln.endswith("."):
                flush()
                cur_sec = ln
                continue
            mq = q_re.match(ln)
            if mq:
                qnum = mq.group(1) or mq.group(2) or mq.group(3)
                rest = (mq.group(4) or "").strip()
                # Avoid splitting on standalone tiny numbers in tables unless prefixed with Q/Query
                if mq.group(1) or mq.group(2) or (len(rest) >= 15 and int(qnum) <= 250):
                    flush()
                    cur_q = f"Q{qnum}"
                    cur_page = p_idx if has_pages else None
                    cur_buf = [ln]
                    continue
            cur_buf.append(ln)
    flush()

    if not raw_items:
        raw_items = [{"para": "Q0", "chapter": "", "heading": "", "page": 1 if has_pages else None, "text": text.strip()}]

    chunks: list[dict[str, Any]] = []
    seen_ids: Counter[str] = Counter()
    for item in raw_items:
        parts = split_long_text(item["text"], MAX_CHUNK_CHARS)
        is_split = len(parts) > 1
        base_para = item["para"]
        seen_ids[base_para] += 1
        occ = seen_ids[base_para]
        para_key = base_para if occ == 1 else f"{base_para}~{occ}"
        for idx_p, part_txt in enumerate(parts, 1):
            cid = f"{doc_id}:{para_key}" if not is_split else f"{doc_id}:{para_key}#{idx_p}"
            ch: dict[str, Any] = {
                "id": cid,
                "docId": doc_id,
                "para": base_para,
                "chapter": item["chapter"],
                "heading": item["heading"],
                "text": part_txt,
            }
            if has_pages:
                ch["page"] = item["page"]
            if is_split:
                ch["split"] = True
                ch["part"] = idx_p
                ch["parts"] = len(parts)
            chunks.append(ch)

    q_count = len({c["para"] for c in chunks if c["para"].startswith("Q") and c["para"] != "Q0"})
    return chunks, {"questionsFound": q_count, "totalChunks": len(chunks), "hasPdfPages": has_pages}

def tokenize(text: str) -> list[str]:
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return [t for t in tokens if len(t) >= 2 and t not in STOP_WORDS and not (t.isdigit() and len(t) > 6)]


def discover_amendments(
    master_sources: list[dict[str, Any]],
    cache_dir: Path | None,
) -> list[dict[str, Any]]:
    master_ids = {m["id"] for m in master_sources}

    def extract_subject(title: str) -> str:
        t = re.sub(r"\s+", " ", title).strip()
        m = re.search(r"\(([^)]+)\)", t)
        inner = m.group(1).lower() if m else t.lower()
        inner = re.sub(r"urban\s+co-?operative\s+banks\s*[-–—:]\s*", "", inner)
        return re.sub(r"[^a-z0-9]+", " ", inner).strip()

    master_subjects = {m["id"]: extract_subject(m["title"]) for m in master_sources}

    def match_parent(title: str) -> str | None:
        subj = extract_subject(title)
        subj_words = set(subj.split())
        best_id, best_score = None, 0.0
        for mid, msubj in master_subjects.items():
            if subj == msubj:
                return mid
            mwords = set(msubj.split())
            if not mwords:
                continue
            score = len(subj_words & mwords) / max(len(subj_words), len(mwords))
            if score > best_score:
                best_score = score
                best_id = mid
        return best_id if best_score >= 0.5 else None

    amendments: dict[str, dict[str, Any]] = {}

    # 1. Fetch or load Fs_AmendmentDirections.aspx
    fs_path = (cache_dir / "fs_amendments.html") if cache_dir else Path("/tmp/rbi_amendments.html")
    if not fs_path.exists() or fs_path.stat().st_size < 10_000:
        curl_fetch("https://www.rbi.org.in/scripts/Fs_AmendmentDirections.aspx", fs_path, timeout=30)
    if fs_path.exists() and fs_path.stat().st_size > 5000:
        asoup = BeautifulSoup(fs_path.read_text(encoding="utf-8", errors="replace"), "html.parser")
        for a in asoup.find_all("a", href=True):
            txt = re.sub(r"\s+", " ", a.get_text(" ", strip=True))
            href = a["href"]
            low = txt.lower()
            if not ("urban co-operative" in low or "urban cooperative" in low or "priority sector lending" in low):
                continue
            if "amendment" not in low:
                continue
            m = re.search(r"NotificationUser\.aspx\?.*?Id=(\d+)", href, re.I)
            if m and m.group(1) not in master_ids:
                nid = m.group(1)
                amendments[nid] = {
                    "id": f"amend-{nid}",
                    "notifId": nid,
                    "title": txt,
                    "rbiUrl": f"https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id={nid}&Mode=0",
                    "parent": match_parent(txt),
                }

    # 2. Scan each Master Direction HTML for footnote amendment links
    for msrc in master_sources:
        mid = msrc["id"]
        mpath = (cache_dir / "masters" / f"{mid}.html") if cache_dir else None
        if not mpath or not mpath.exists():
            continue
        soup = BeautifulSoup(mpath.read_text(encoding="utf-8", errors="replace"), "html.parser")
        for a in soup.find_all("a", href=True):
            href = a["href"]
            mm = re.search(r"NotificationUser\.aspx\?.*?Id=(\d+)", href, re.I)
            if not mm or mm.group(1) in master_ids:
                continue
            nid = mm.group(1)
            txt = re.sub(r"\s+", " ", a.get_text(" ", strip=True))
            ptxt = a.parent.get_text(" ", strip=True) if a.parent else txt
            if "amendment" in txt.lower() or (
                "amendment" in ptxt.lower()
                and any(k in ptxt.lower() for k in ("urban co-operative", "urban cooperative", "priority sector"))
            ):
                if nid not in amendments:
                    amendments[nid] = {
                        "id": f"amend-{nid}",
                        "notifId": nid,
                        "title": txt if len(txt) > 15 else ptxt[:160],
                        "rbiUrl": f"https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id={nid}&Mode=0",
                        "parent": mid,
                    }

    return [amendments[k] for k in sorted(amendments.keys(), key=int)]


def write_chunks_for_doc(doc_id: str, chunks: list[dict[str, Any]]) -> list[str]:
    chunks_dir = DOCS_DIR / "chunks"
    chunks_dir.mkdir(parents=True, exist_ok=True)
    # Remove any stale chunk files for this doc
    for old in chunks_dir.glob(f"{doc_id}-*.json"):
        old.unlink()
    chunk_files: list[str] = []
    for i in range(0, len(chunks), CHUNKS_PER_FILE):
        part_num = (i // CHUNKS_PER_FILE) + 1
        fname = f"{doc_id}-{part_num}.json"
        batch = chunks[i : i + CHUNKS_PER_FILE]
        (chunks_dir / fname).write_text(
            json.dumps(batch, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8",
        )
        chunk_files.append(fname)
    return chunk_files


def build_shards(all_chunk_records: list[dict[str, Any]]) -> dict[str, Any]:
    index_dir = DOCS_DIR / "index"
    index_dir.mkdir(parents=True, exist_ok=True)
    for old in index_dir.glob("*.json"):
        if old.name == "doc-map.json":
            continue
        old.unlink()

    # BM25 statistics across all chunks
    num_docs = len(all_chunk_records)
    doc_lens = [len(rec["tokens"]) for rec in all_chunk_records]
    avg_dl = sum(doc_lens) / max(1, num_docs)

    df: Counter[str] = Counter()
    tf_list: list[Counter[str]] = []
    for rec in all_chunk_records:
        c = Counter(rec["tokens"])
        tf_list.append(c)
        for term in c:
            df[term] += 1

    k1 = 1.5
    b = 0.75
    postings: dict[str, list[list[Any]]] = defaultdict(list)

    for idx_rec, rec in enumerate(all_chunk_records):
        dl = doc_lens[idx_rec]
        c = tf_list[idx_rec]
        title_boost_terms = rec.get("titleTerms", set())
        for term, tf in c.items():
            idf = math.log(1.0 + (num_docs - df[term] + 0.5) / (df[term] + 0.5))
            score = idf * ((tf * (k1 + 1.0)) / (tf + k1 * (1.0 - b + b * dl / avg_dl)))
            if term in title_boost_terms:
                score *= 1.65
            postings[term].append([rec["docId"], rec["chunkFile"], rec["chunkIdx"], round(score, 2)])

    # Sort each term's postings by descending weight
    for term in postings:
        postings[term].sort(key=lambda x: x[3], reverse=True)

    # Group by 2-character prefix; split to 3-char if > MAX_SHARD_BYTES
    buckets_2: dict[str, dict[str, list[list[Any]]]] = defaultdict(dict)
    for term, plist in postings.items():
        prefix2 = term[:2]
        buckets_2[prefix2][term] = plist

    split_prefixes: list[str] = []
    shard_sizes: dict[str, int] = {}

    for p2, term_map in sorted(buckets_2.items()):
        payload = json.dumps(term_map, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        if len(payload) <= MAX_SHARD_BYTES:
            out_path = index_dir / f"{p2}.json"
            out_path.write_bytes(payload)
            shard_sizes[out_path.name] = len(payload)
        else:
            split_prefixes.append(p2)
            buckets_3: dict[str, dict[str, list[list[Any]]]] = defaultdict(dict)
            for term, plist in term_map.items():
                p3 = term[:3] if len(term) >= 3 else term
                buckets_3[p3][term] = plist
            for p3, tmap3 in sorted(buckets_3.items()):
                payload3 = json.dumps(tmap3, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
                # If a 3-char shard still exceeds 145 KB, trim lowest-weight tail postings per term
                if len(payload3) > MAX_SHARD_BYTES:
                    cap = 200
                    while len(payload3) > MAX_SHARD_BYTES and cap >= 20:
                        trimmed = {t: pl[:cap] for t, pl in tmap3.items()}
                        payload3 = json.dumps(trimmed, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
                        cap = int(cap * 0.75)
                out_path = index_dir / f"{p3}.json"
                out_path.write_bytes(payload3)
                shard_sizes[out_path.name] = len(payload3)

    aliases_obj = {
        "splitPrefixes": sorted(split_prefixes),
        "synonyms": {
            "single": ["individual", "sbl"],
            "limit": ["ceiling", "ceilings", "limits"],
            "limits": ["ceiling", "ceilings", "limit"],
            "re-verification": ["periodic", "updation"],
            "reverification": ["periodic", "updation"],
            "periodicity": ["periodic", "updation"],
            "applicability": ["applicable", "scope", "commencement"],
            "norms": ["conditions", "prudential"],
            "refund": ["withdraw", "reduce"],
            "ltv": ["value", "collateral"],
        },
        "aliases": REGULATORY_ALIASES,
    }
    aliases_path = index_dir / "aliases.json"
    aliases_bytes = json.dumps(aliases_obj, ensure_ascii=False, indent=2).encode("utf-8")
    aliases_path.write_bytes(aliases_bytes)

    biggest = max(shard_sizes.items(), key=lambda x: x[1]) if shard_sizes else ("", 0)
    return {
        "shardCount": len(shard_sizes),
        "splitPrefixes": sorted(split_prefixes),
        "biggestShard": biggest[0],
        "biggestShardBytes": biggest[1],
        "totalTerms": len(postings),
    }


def rebuild_from_text(stats_out: Path) -> None:
    """Rebuild chunks, search shards, and manifest offline from existing docs/text/*.txt."""
    manifest_path = DOCS_DIR / "manifest.json"
    existing_manifest: list[dict[str, Any]] = json.loads(manifest_path.read_text(encoding="utf-8"))
    all_chunk_records: list[dict[str, Any]] = []
    coverage_report: list[dict[str, Any]] = []

    for entry in existing_manifest:
        doc_id = entry["id"]
        kind = entry["kind"]
        tpath = DOCS_DIR / "text" / f"{doc_id}.txt"
        raw_txt = tpath.read_text(encoding="utf-8")
        text = raw_txt.strip()

        if kind in ("master", "amendment"):
            chunks, cov = chunk_direction(doc_id, text)
        elif kind == "report":
            has_pages = "\f" in text
            chunks, cov = chunk_free_ai(doc_id, text, has_pages=has_pages)
        elif kind == "faq":
            has_pages = "\f" in text
            chunks, cov = chunk_faq(doc_id, text, has_pages=has_pages)
            entry["items"] = cov["questionsFound"]
        else:
            chunks, cov = chunk_direction(doc_id, text)

        chunk_files = write_chunks_for_doc(doc_id, chunks)
        entry["chunkFiles"] = chunk_files
        entry["textSha256"] = hashlib.sha256(raw_txt.encode("utf-8")).hexdigest()[:16]

        title_terms = set(tokenize(entry.get("title", "")))
        for cf_idx, cf_name in enumerate(chunk_files):
            batch = chunks[cf_idx * CHUNKS_PER_FILE : (cf_idx + 1) * CHUNKS_PER_FILE]
            for c_idx, ch in enumerate(batch):
                toks = tokenize(f"{ch['para']} {ch['chapter']} {ch['heading']} {ch['text']}")
                all_chunk_records.append({
                    "docId": doc_id,
                    "chunkFile": cf_name,
                    "chunkIdx": c_idx,
                    "tokens": toks,
                    "titleTerms": (title_terms if (cf_idx == 0 and c_idx == 0) else set()) | set(tokenize(f"{ch['para']} {ch['chapter']} {ch['heading']}")),
                })

        coverage_report.append({
            "id": doc_id,
            "kind": kind,
            "parent": entry.get("parent"),
            "title": entry.get("title", ""),
            "updatedAsOn": entry.get("updatedAsOn", ""),
            "chars": len(text),
            **cov,
        })

    shard_stats = build_shards(all_chunk_records)
    manifest_bytes = json.dumps(existing_manifest, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    if len(manifest_bytes) > MAX_MANIFEST_BYTES:
        print(f"WARNING: manifest.json is {len(manifest_bytes)} bytes (> {MAX_MANIFEST_BYTES})", file=sys.stderr)
    manifest_path.write_bytes(manifest_bytes)

    stats = {
        "mode": "from-text",
        "counts": {
            "masters": sum(1 for d in existing_manifest if d["kind"] == "master"),
            "amendments": sum(1 for d in existing_manifest if d["kind"] == "amendment"),
            "reports": sum(1 for d in existing_manifest if d["kind"] == "report"),
            "faqs": sum(1 for d in existing_manifest if d["kind"] == "faq"),
            "total": len(existing_manifest),
        },
        "totalChunks": len(all_chunk_records),
        "manifestBytes": len(manifest_bytes),
        "shards": shard_stats,
        "coverage": coverage_report,
    }
    stats_out.parent.mkdir(parents=True, exist_ok=True)
    stats_out.write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")
    print(
        f"Rebuilt offline {stats['counts']['total']} docs, {stats['totalChunks']} chunks, "
        f"{shard_stats['shardCount']} shards (biggest: {shard_stats['biggestShard']} = {shard_stats['biggestShardBytes']} B), "
        f"manifest: {len(manifest_bytes)} B"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Build docs/ RBI original texts library.")
    parser.add_argument("--cache-dir", type=Path, default=Path("/tmp/rbi_cache"))
    parser.add_argument("--live", action="store_true", help="Ignore HTML cache and re-fetch from rbi.org.in")
    parser.add_argument("--skip-pdfs", action="store_true", help="Skip downloading PDFs from rbidocs.rbi.org.in")
    parser.add_argument("--from-text", action="store_true", help="Rebuild chunks, index shards, and manifest offline from existing docs/text/*.txt")
    parser.add_argument("--stats-out", type=Path, default=Path("/tmp/rbi_cache/build_stats.json"))
    args = parser.parse_args()

    if args.from_text:
        rebuild_from_text(args.stats_out)
        return

    sources = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))
    cache_dir: Path = args.cache_dir
    (cache_dir / "masters").mkdir(parents=True, exist_ok=True)
    (cache_dir / "amendments").mkdir(parents=True, exist_ok=True)
    (cache_dir / "pdfs").mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "text").mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "chunks").mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "index").mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "pdf").mkdir(parents=True, exist_ok=True)

    fetched_iso = now_ist_iso()
    manifest: list[dict[str, Any]] = []
    all_chunk_records: list[dict[str, Any]] = []
    coverage_report: list[dict[str, Any]] = []
    failed_docs: list[dict[str, Any]] = []
    pdf_failures: list[dict[str, Any]] = []
    pdf_copied = 0
    total_pdf_bytes = 0
    consecutive_pdf_blocks = 0

    def try_fetch_pdf(doc_id: str, rbi_pdf_url: str | None) -> tuple[str | None, str | None, Path | None]:
        nonlocal pdf_copied, total_pdf_bytes, consecutive_pdf_blocks
        if not rbi_pdf_url or args.skip_pdfs:
            return None, None, None
        if consecutive_pdf_blocks >= 3:
            pdf_failures.append({"id": doc_id, "url": rbi_pdf_url, "reason": "skipped after rbidocs.rbi.org.in bot block"})
            return None, None, None
        pdf_dest = cache_dir / "pdfs" / f"{doc_id}.pdf"
        code, size = curl_fetch(rbi_pdf_url, pdf_dest, timeout=30)
        head = pdf_dest.read_bytes()[:32] if pdf_dest.exists() else b""
        if code != 200 or not head.startswith(b"%PDF"):
            consecutive_pdf_blocks += 1
            reason = f"HTTP {code}" if code != 200 else f"HTML bot challenge ({size} bytes, non-PDF)"
            pdf_failures.append({"id": doc_id, "url": rbi_pdf_url, "reason": reason})
            return None, None, None
        consecutive_pdf_blocks = 0
        if size > MAX_PDF_BYTES:
            pdf_failures.append({"id": doc_id, "url": rbi_pdf_url, "reason": f"exceeds 25 MB ({size} bytes)"})
            return None, None, None
        if total_pdf_bytes + size > MAX_TOTAL_PDF_BYTES:
            pdf_failures.append({"id": doc_id, "url": rbi_pdf_url, "reason": "docs/pdf/ 300 MB cap reached"})
            return None, None, None
        raw_bytes = pdf_dest.read_bytes()
        sha = hashlib.sha256(raw_bytes).hexdigest()
        out_pdf = DOCS_DIR / "pdf" / f"{doc_id}.pdf"
        out_pdf.write_bytes(raw_bytes)
        pdf_copied += 1
        total_pdf_bytes += size
        return f"pdf/{doc_id}.pdf", sha, out_pdf

    # 1. Process all 37 UCB Master Directions
    for msrc in sources["masters"]:
        doc_id = msrc["id"]
        html_path = cache_dir / "masters" / f"{doc_id}.html"
        if args.live or not html_path.exists() or html_path.stat().st_size < 10_000:
            code, size = curl_fetch(msrc["rbiUrl"], html_path, timeout=30)
            if code != 200 or size < 5000:
                failed_docs.append({"id": doc_id, "kind": "master", "url": msrc["rbiUrl"], "reason": f"HTTP {code}, {size} bytes"})
                continue

        parsed = extract_rbi_html(html_path.read_text(encoding="utf-8", errors="replace"), expected_title=msrc["title"])
        text = parsed["text"]
        (DOCS_DIR / "text" / f"{doc_id}.txt").write_text(text + "\n", encoding="utf-8")

        chunks, cov = chunk_direction(doc_id, text)
        chunk_files = write_chunks_for_doc(doc_id, chunks)
        title_terms = set(tokenize(parsed["title"]))
        for cf_idx, cf_name in enumerate(chunk_files):
            batch = chunks[cf_idx * CHUNKS_PER_FILE : (cf_idx + 1) * CHUNKS_PER_FILE]
            for c_idx, ch in enumerate(batch):
                toks = tokenize(f"{ch['para']} {ch['chapter']} {ch['heading']} {ch['text']}")
                all_chunk_records.append({
                    "docId": doc_id,
                    "chunkFile": cf_name,
                    "chunkIdx": c_idx,
                    "tokens": toks,
                    "titleTerms": (title_terms if (cf_idx == 0 and c_idx == 0) else set()) | set(tokenize(f"{ch['para']} {ch['chapter']} {ch['heading']}")),
                })

        pdf_url, sha256, _ = try_fetch_pdf(doc_id, parsed["rbiPdfUrl"])
        manifest.append({
            "id": doc_id,
            "kind": "master",
            "parent": None,
            "title": parsed["title"],
            "ref": parsed["ref"] or msrc.get("ref", ""),
            "updatedAsOn": parsed["updatedAsOn"],
            "rbiUrl": msrc["rbiUrl"],
            "pdfUrl": pdf_url,
            "sha256": sha256,
            "fetched": fetched_iso,
            "chars": len(text),
            "chunkFiles": chunk_files,
        })
        coverage_report.append({
            "id": doc_id,
            "kind": "master",
            "title": parsed["title"],
            "updatedAsOn": parsed["updatedAsOn"],
            "chars": len(text),
            **cov,
        })

    # 2. Discover and process separate Amending Directions
    amend_list = discover_amendments(sources["masters"], cache_dir)
    for asrc in amend_list:
        doc_id = asrc["id"]
        nid = asrc["notifId"]
        html_path = cache_dir / "amendments" / f"{nid}.html"
        if args.live or not html_path.exists() or html_path.stat().st_size < 3000:
            code, size = curl_fetch(asrc["rbiUrl"], html_path, timeout=30)
            if code != 200 or size < 3000:
                failed_docs.append({"id": doc_id, "kind": "amendment", "url": asrc["rbiUrl"], "reason": f"HTTP {code}, {size} bytes"})
                continue

        parsed = extract_rbi_html(html_path.read_text(encoding="utf-8", errors="replace"), expected_title=asrc["title"])
        text = parsed["text"]
        if len(text) < 200:
            failed_docs.append({"id": doc_id, "kind": "amendment", "url": asrc["rbiUrl"], "reason": f"extracted text too short ({len(text)} chars)"})
            continue
        (DOCS_DIR / "text" / f"{doc_id}.txt").write_text(text + "\n", encoding="utf-8")

        chunks, cov = chunk_direction(doc_id, text)
        chunk_files = write_chunks_for_doc(doc_id, chunks)
        title_terms = set(tokenize(parsed["title"]))
        for cf_idx, cf_name in enumerate(chunk_files):
            batch = chunks[cf_idx * CHUNKS_PER_FILE : (cf_idx + 1) * CHUNKS_PER_FILE]
            for c_idx, ch in enumerate(batch):
                toks = tokenize(f"{ch['para']} {ch['chapter']} {ch['heading']} {ch['text']}")
                all_chunk_records.append({
                    "docId": doc_id,
                    "chunkFile": cf_name,
                    "chunkIdx": c_idx,
                    "tokens": toks,
                    "titleTerms": (title_terms if (cf_idx == 0 and c_idx == 0) else set()) | set(tokenize(f"{ch['para']} {ch['chapter']} {ch['heading']}")),
                })

        pdf_url, sha256, _ = try_fetch_pdf(doc_id, parsed["rbiPdfUrl"])
        manifest.append({
            "id": doc_id,
            "kind": "amendment",
            "parent": asrc["parent"],
            "title": parsed["title"],
            "ref": parsed["ref"],
            "updatedAsOn": parsed["updatedAsOn"],
            "rbiUrl": asrc["rbiUrl"],
            "pdfUrl": pdf_url,
            "sha256": sha256,
            "fetched": fetched_iso,
            "chars": len(text),
            "chunkFiles": chunk_files,
        })
        coverage_report.append({
            "id": doc_id,
            "kind": "amendment",
            "parent": asrc["parent"],
            "title": parsed["title"],
            "updatedAsOn": parsed["updatedAsOn"],
            "chars": len(text),
            **cov,
        })

    # 3. Process FREE-AI Committee Report (2025)
    for rsrc in sources["reports"]:
        doc_id = rsrc["id"]
        pdf_url, sha256, local_pdf = try_fetch_pdf(doc_id, rsrc.get("rbiPdfUrl"))
        has_pages = False
        if local_pdf and local_pdf.exists():
            txt_tmp = cache_dir / f"{doc_id}.txt"
            subprocess.run(["pdftotext", "-layout", str(local_pdf), str(txt_tmp)], check=True)
            text = txt_tmp.read_text(encoding="utf-8", errors="replace").strip()
            has_pages = True
        else:
            html_path = cache_dir / f"{doc_id}.html"
            if not html_path.exists() or html_path.stat().st_size < 10_000:
                curl_fetch(rsrc["rbiUrl"], html_path, timeout=30)
            parsed = extract_rbi_html(html_path.read_text(encoding="utf-8", errors="replace"), expected_title=rsrc["title"])
            text = parsed["text"]

        (DOCS_DIR / "text" / f"{doc_id}.txt").write_text(text + "\n", encoding="utf-8")
        chunks, cov = chunk_free_ai(doc_id, text, has_pages=has_pages)
        chunk_files = write_chunks_for_doc(doc_id, chunks)
        title_terms = set(tokenize(rsrc["title"]))
        for cf_idx, cf_name in enumerate(chunk_files):
            batch = chunks[cf_idx * CHUNKS_PER_FILE : (cf_idx + 1) * CHUNKS_PER_FILE]
            for c_idx, ch in enumerate(batch):
                toks = tokenize(f"{ch['para']} {ch['chapter']} {ch['heading']} {ch['text']}")
                all_chunk_records.append({
                    "docId": doc_id,
                    "chunkFile": cf_name,
                    "chunkIdx": c_idx,
                    "tokens": toks,
                    "titleTerms": (title_terms if (cf_idx == 0 and c_idx == 0) else set()) | set(tokenize(f"{ch['para']} {ch['chapter']} {ch['heading']}")),
                })

        manifest.append({
            "id": doc_id,
            "kind": "report",
            "parent": None,
            "title": rsrc["title"],
            "ref": rsrc["ref"],
            "updatedAsOn": "August 13, 2025",
            "rbiUrl": rsrc["rbiPdfUrl"] if has_pages else rsrc["rbiUrl"],
            "pdfUrl": pdf_url,
            "sha256": sha256,
            "fetched": fetched_iso,
            "chars": len(text),
            "chunkFiles": chunk_files,
        })
        coverage_report.append({
            "id": doc_id,
            "kind": "report",
            "title": rsrc["title"],
            "updatedAsOn": "August 13, 2025",
            "chars": len(text),
            **cov,
        })


    # 3b. Process official RBI FAQs related to the Directions
    (cache_dir / "faqs").mkdir(parents=True, exist_ok=True)
    for fsrc in sources.get("faqs", []):
        doc_id = fsrc["id"]
        fmt = fsrc.get("format", "html")
        pdf_url = None
        sha256 = None
        has_pages = False
        if fmt == "pdf":
            pdf_cache = cache_dir / "faqs" / f"{doc_id}.pdf"
            if args.live or not pdf_cache.exists() or pdf_cache.stat().st_size < 1000:
                code, size = curl_fetch(fsrc["rbiUrl"], pdf_cache, timeout=30)
                if code != 200 or not pdf_cache.read_bytes()[:4].startswith(b"%PDF"):
                    failed_docs.append({"id": doc_id, "kind": "faq", "url": fsrc["rbiUrl"], "reason": f"HTTP {code}, non-PDF"})
                    continue
            raw_pdf = pdf_cache.read_bytes()
            if len(raw_pdf) <= MAX_PDF_BYTES and total_pdf_bytes + len(raw_pdf) <= MAX_TOTAL_PDF_BYTES:
                sha256 = hashlib.sha256(raw_pdf).hexdigest()
                out_pdf = DOCS_DIR / "pdf" / f"{doc_id}.pdf"
                out_pdf.parent.mkdir(parents=True, exist_ok=True)
                out_pdf.write_bytes(raw_pdf)
                pdf_url = f"pdf/{doc_id}.pdf"
                pdf_copied += 1
                total_pdf_bytes += len(raw_pdf)
            txt_tmp = cache_dir / "faqs" / f"{doc_id}.txt"
            subprocess.run(["pdftotext", "-layout", str(pdf_cache), str(txt_tmp)], check=True)
            text = txt_tmp.read_text(encoding="utf-8", errors="replace").strip()
            has_pages = True
            upd = fsrc.get("updatedAsOn", "")
        else:
            html_path = cache_dir / "faqs" / f"{doc_id}.html"
            if args.live or not html_path.exists() or html_path.stat().st_size < 3000:
                code, size = curl_fetch(fsrc["rbiUrl"], html_path, timeout=30)
                if code != 200 or size < 3000:
                    failed_docs.append({"id": doc_id, "kind": "faq", "url": fsrc["rbiUrl"], "reason": f"HTTP {code}, {size} bytes"})
                    continue
            parsed = extract_rbi_html(html_path.read_text(encoding="utf-8", errors="replace"), expected_title=fsrc["title"])
            text = parsed["text"]
            upd = parsed["updatedAsOn"] or fsrc.get("updatedAsOn", "")
            pdf_url, sha256, _ = try_fetch_pdf(doc_id, parsed["rbiPdfUrl"])

        (DOCS_DIR / "text" / f"{doc_id}.txt").write_text(text + "\n", encoding="utf-8")
        chunks, cov = chunk_faq(doc_id, text, has_pages=has_pages)
        chunk_files = write_chunks_for_doc(doc_id, chunks)
        title_terms = set(tokenize(fsrc["title"]))
        for cf_idx, cf_name in enumerate(chunk_files):
            batch = chunks[cf_idx * CHUNKS_PER_FILE : (cf_idx + 1) * CHUNKS_PER_FILE]
            for c_idx, ch in enumerate(batch):
                toks = tokenize(f"{ch['para']} {ch['chapter']} {ch['heading']} {ch['text']}")
                all_chunk_records.append({
                    "docId": doc_id,
                    "chunkFile": cf_name,
                    "chunkIdx": c_idx,
                    "tokens": toks,
                    "titleTerms": (title_terms if (cf_idx == 0 and c_idx == 0) else set()) | set(tokenize(f"{ch['para']} {ch['chapter']} {ch['heading']}")),
                })

        manifest.append({
            "id": doc_id,
            "kind": "faq",
            "parent": fsrc.get("parent"),
            "title": fsrc["title"],
            "ref": "",
            "updatedAsOn": upd,
            "rbiUrl": fsrc["rbiUrl"],
            "pdfUrl": pdf_url,
            "sha256": sha256,
            "fetched": fetched_iso,
            "chars": len(text),
            "items": cov["questionsFound"],
            "chunkFiles": chunk_files,
        })
        coverage_report.append({
            "id": doc_id,
            "kind": "faq",
            "parent": fsrc.get("parent"),
            "title": fsrc["title"],
            "updatedAsOn": upd,
            "chars": len(text),
            **cov,
        })

    # 4. Build sharded BM25 index
    shard_stats = build_shards(all_chunk_records)

    # 4b. Enrich manifest with textSha256, issuedDate (ISO YYYY-MM-DD), and scope ("ucb" | "cross-bank")
    MONTH_MAP = {
        "january": 1, "jan": 1, "february": 2, "feb": 2, "march": 3, "mar": 3,
        "april": 4, "apr": 4, "may": 5, "june": 6, "jun": 6, "july": 7, "jul": 7,
        "august": 8, "aug": 8, "september": 9, "sep": 9, "sept": 9,
        "october": 10, "oct": 10, "november": 11, "nov": 11, "december": 12, "dec": 12,
    }
    def parse_iso_date(*candidates: str) -> str:
        for raw in candidates:
            if not raw:
                continue
            m = re.search(r"\b(January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\s+(\d{1,2}),?\s+(20\d{2})\b", raw, re.I)
            if m:
                mon = MONTH_MAP[m.group(1).lower()]
                return f"{int(m.group(3)):04d}-{mon:02d}-{int(m.group(2)):02d}"
            m2 = re.search(r"\b(\d{1,2})\s+(January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec),?\s+(20\d{2})\b", raw, re.I)
            if m2:
                mon = MONTH_MAP[m2.group(2).lower()]
                return f"{int(m2.group(3)):04d}-{mon:02d}-{int(m2.group(1)):02d}"
            m3 = re.search(r"\b(\d{2})\.(\d{2})\.(20\d{2})\b", raw)
            if m3:
                return f"{int(m3.group(3)):04d}-{int(m3.group(2)):02d}-{int(m3.group(1)):02d}"
        return ""

    for entry in manifest:
        tpath = DOCS_DIR / "text" / f"{entry['id']}.txt"
        raw_txt = tpath.read_text(encoding="utf-8") if tpath.exists() else ""
        entry["textSha256"] = hashlib.sha256(raw_txt.encode("utf-8")).hexdigest()[:16]
        entry["issuedDate"] = parse_iso_date(entry.get("ref", ""), entry.get("updatedAsOn", ""), raw_txt[:800])
        is_cross_bank = (
            entry["id"] == "12799"
            or entry.get("parent") == "12799"
            or entry["kind"] in ("faq", "report")
        )
        entry["scope"] = "cross-bank" if is_cross_bank else "ucb"

    # 4c. Write docs/index/doc-map.json linking Gullak IDs (01..37) -> RBI docId, amendments, and FAQs
    by_gullak: dict[str, dict[str, Any]] = {}
    amend_by_parent: dict[str, list[str]] = defaultdict(list)
    faq_by_parent: dict[str, list[str]] = defaultdict(list)
    for entry in manifest:
        if entry["kind"] == "amendment" and entry.get("parent"):
            amend_by_parent[entry["parent"]].append(entry["id"])
        elif entry["kind"] == "faq" and entry.get("parent"):
            faq_by_parent[entry["parent"]].append(entry["id"])
    by_doc = {e["id"]: e for e in manifest}
    for msrc in sources.get("masters", []):
        gid = msrc.get("gullakId")
        did = msrc["id"]
        if gid and did in by_doc:
            e = by_doc[did]
            by_gullak[gid] = {
                "docId": did,
                "slug": msrc.get("slug", ""),
                "title": e["title"],
                "scope": e["scope"],
                "issuedDate": e["issuedDate"],
                "updatedAsOn": e["updatedAsOn"],
                "amendments": sorted(amend_by_parent.get(did, [])),
                "faqs": sorted(faq_by_parent.get(did, [])),
            }
    doc_map_obj = {
        "byGullakId": dict(sorted(by_gullak.items())),
        "docIdToGullakId": {v["docId"]: k for k, v in sorted(by_gullak.items())},
        "unlinkedFaqs": sorted([e["id"] for e in manifest if e["kind"] == "faq" and not e.get("parent")]),
        "reports": sorted([e["id"] for e in manifest if e["kind"] == "report"]),
    }
    (DOCS_DIR / "index" / "doc-map.json").write_bytes(
        json.dumps(doc_map_obj, ensure_ascii=False, indent=2).encode("utf-8")
    )

    # 5. Write docs/manifest.json (compact to stay well under 60 KB)
    manifest_bytes = json.dumps(manifest, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    if len(manifest_bytes) > MAX_MANIFEST_BYTES:
        print(f"WARNING: manifest.json is {len(manifest_bytes)} bytes (> {MAX_MANIFEST_BYTES})", file=sys.stderr)
    (DOCS_DIR / "manifest.json").write_bytes(manifest_bytes)

    stats = {
        "fetched": fetched_iso,
        "counts": {
            "masters": sum(1 for d in manifest if d["kind"] == "master"),
            "amendments": sum(1 for d in manifest if d["kind"] == "amendment"),
            "reports": sum(1 for d in manifest if d["kind"] == "report"),
            "faqs": sum(1 for d in manifest if d["kind"] == "faq"),
            "total": len(manifest),
        },
        "totalChunks": len(all_chunk_records),
        "manifestBytes": len(manifest_bytes),
        "pdfCopied": pdf_copied,
        "totalPdfBytes": total_pdf_bytes,
        "pdfFailures": pdf_failures,
        "failedDocs": failed_docs,
        "shards": shard_stats,
        "coverage": coverage_report,
    }
    args.stats_out.parent.mkdir(parents=True, exist_ok=True)
    args.stats_out.write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")

    print(
        f"Built {stats['counts']['total']} docs "
        f"({stats['counts']['masters']} masters, {stats['counts']['amendments']} amendments, "
        f"{stats['counts']['reports']} report, {stats['counts']['faqs']} faqs), {stats['totalChunks']} chunks, "
        f"{shard_stats['shardCount']} shards (biggest: {shard_stats['biggestShard']} = {shard_stats['biggestShardBytes']} B), "
        f"manifest: {len(manifest_bytes)} B, PDFs copied: {pdf_copied}"
    )


if __name__ == "__main__":
    main()
