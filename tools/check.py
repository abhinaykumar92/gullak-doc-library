#!/usr/bin/env python3
"""Verify integrity and size limits of the docs/ RBI original texts library."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"

MAX_MANIFEST_BYTES = 60_000
MAX_SHARD_BYTES = 150_000
MAX_CHUNK_CHARS = 2000
MAX_PDF_BYTES = 25 * 1024 * 1024
MAX_TOTAL_PDF_BYTES = 300 * 1024 * 1024
MAX_REPO_DOCS_BYTES = 60 * 1024 * 1024


def main() -> int:
    errors: list[str] = []

    manifest_path = DOCS_DIR / "manifest.json"
    if not manifest_path.exists():
        print("FAIL: docs/manifest.json is missing")
        return 1

    manifest_size = manifest_path.stat().st_size
    if manifest_size > MAX_MANIFEST_BYTES:
        errors.append(f"docs/manifest.json is {manifest_size} bytes (limit {MAX_MANIFEST_BYTES})")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest, list) or not manifest:
        print("FAIL: docs/manifest.json is empty or not a list")
        return 1

    # Load all shards to check size limits and collect indexed doc IDs
    index_dir = DOCS_DIR / "index"
    aliases_path = index_dir / "aliases.json"
    if not aliases_path.exists():
        errors.append("docs/index/aliases.json is missing")
    doc_map_path = index_dir / "doc-map.json"
    if not doc_map_path.exists():
        errors.append("docs/index/doc-map.json is missing")
    else:
        dm = json.loads(doc_map_path.read_text(encoding="utf-8"))
        if len(dm.get("byGullakId", {})) < 37:
            errors.append(f"docs/index/doc-map.json maps only {len(dm.get('byGullakId', {}))} Gullak IDs (expected 37)")

    indexed_docs: set[str] = set()
    shard_count = 0
    biggest_shard = ("", 0)
    for spath in sorted(index_dir.glob("*.json")):
        if spath.name in ("aliases.json", "doc-map.json"):
            continue
        shard_count += 1
        sz = spath.stat().st_size
        if sz > biggest_shard[1]:
            biggest_shard = (spath.name, sz)
        if sz > MAX_SHARD_BYTES:
            errors.append(f"Shard {spath.name} is {sz} bytes (limit {MAX_SHARD_BYTES})")
        data = json.loads(spath.read_text(encoding="utf-8"))
        for postings in data.values():
            for row in postings:
                indexed_docs.add(row[0])

    # Check every manifest entry has text, chunks, shards, and valid PDF if present
    total_chunks = 0
    total_pdf_bytes = 0
    pdf_count = 0
    for entry in manifest:
        doc_id = entry["id"]
        txt_path = DOCS_DIR / "text" / f"{doc_id}.txt"
        if not txt_path.exists():
            errors.append(f"{doc_id}: missing text file {txt_path.name}")
        else:
            raw_txt = txt_path.read_text(encoding="utf-8")
            if not raw_txt.strip():
                errors.append(f"{doc_id}: text file is empty")
            expected_hash = hashlib.sha256(raw_txt.encode("utf-8")).hexdigest()[:16]
            if entry.get("textSha256") != expected_hash:
                errors.append(f"{doc_id}: textSha256 mismatch")
            if entry.get("scope") not in ("ucb", "cross-bank"):
                errors.append(f"{doc_id}: invalid or missing scope")

        chunk_files = entry.get("chunkFiles") or []
        if not chunk_files:
            errors.append(f"{doc_id}: no chunkFiles listed in manifest")
        for cf in chunk_files:
            cf_path = DOCS_DIR / "chunks" / cf
            if not cf_path.exists():
                errors.append(f"{doc_id}: missing chunk file {cf}")
                continue
            chunks = json.loads(cf_path.read_text(encoding="utf-8"))
            if not isinstance(chunks, list) or not chunks:
                errors.append(f"{doc_id}: chunk file {cf} is empty")
                continue
            total_chunks += len(chunks)
            for ch in chunks:
                if len(ch.get("text", "")) > MAX_CHUNK_CHARS:
                    errors.append(f"{doc_id}: chunk {ch.get('id')} exceeds {MAX_CHUNK_CHARS} chars")

        if doc_id not in indexed_docs:
            errors.append(f"{doc_id}: not referenced in any index shard")

        pdf_url = entry.get("pdfUrl")
        if pdf_url:
            pdf_path = DOCS_DIR / pdf_url
            if not pdf_path.exists():
                errors.append(f"{doc_id}: missing PDF {pdf_url}")
            else:
                psz = pdf_path.stat().st_size
                total_pdf_bytes += psz
                pdf_count += 1
                if psz > MAX_PDF_BYTES:
                    errors.append(f"{doc_id}: PDF {pdf_url} exceeds 25 MB ({psz} bytes)")
                sha = hashlib.sha256(pdf_path.read_bytes()).hexdigest()
                if entry.get("sha256") and sha != entry["sha256"]:
                    errors.append(f"{doc_id}: PDF sha256 mismatch")

    if total_pdf_bytes > MAX_TOTAL_PDF_BYTES:
        errors.append(f"docs/pdf/ total is {total_pdf_bytes} bytes (limit {MAX_TOTAL_PDF_BYTES})")

    docs_bytes = sum(p.stat().st_size for p in DOCS_DIR.rglob("*") if p.is_file())
    if docs_bytes > MAX_REPO_DOCS_BYTES:
        errors.append(f"docs/ total size is {docs_bytes} bytes (limit {MAX_REPO_DOCS_BYTES})")

    if errors:
        print(f"FAIL: {len(errors)} error(s) found:")
        for e in errors[:30]:
            print(f"  - {e}")
        return 1

    print(
        f"OK: {len(manifest)} manifest entries verified "
        f"({total_chunks} chunks, {shard_count} shards, biggest {biggest_shard[0]} = {biggest_shard[1]} B, "
        f"manifest = {manifest_size} B, PDFs = {pdf_count}, docs/ = {docs_bytes / (1024 * 1024):.2f} MB)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
