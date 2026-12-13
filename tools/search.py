#!/usr/bin/env python3
"""Offline BM25 + alias search over docs/index/ and docs/chunks/.

Reads only docs/manifest.json, docs/index/aliases.json, the needed term shards,
and the top candidate chunk files, matching how the Cloudflare Worker queries
the library.
"""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"

STOP_WORDS = {
    "the", "and", "for", "that", "with", "from", "this", "are", "was", "were",
    "been", "have", "has", "had", "not", "but", "its", "can", "may", "shall",
    "such", "any", "all", "into", "under", "upon", "which", "where", "when",
    "who", "whom", "whose", "than", "then", "also", "only", "other", "their",
    "there", "these", "those", "would", "should", "could", "will", "being",
    "each", "more", "most", "some", "over", "between", "through", "during",
    "before", "after", "above", "below", "about", "against", "within", "without",
    "per", "etc", "viz", "of", "to", "in", "on", "at", "by", "as", "an", "or",
}

TEST_QUESTIONS = [
    "gold loan LTV",
    "single borrower exposure limit",
    "unsecured loans to directors",
    "share capital refund",
    "KYC re-verification periodicity",
    "ALM structural liquidity",
    "dividend declaration norms",
    "investment fluctuation reserve",
    "fraud classification and reporting",
    "concurrent audit applicability",
]


def tokenize_query(q: str) -> list[str]:
    toks = re.findall(r"[a-z0-9]+", q.lower())
    return [t for t in toks if len(t) >= 2 and t not in STOP_WORDS]


def search(query: str, top_k: int = 5) -> list[dict[str, Any]]:
    manifest = json.loads((DOCS_DIR / "manifest.json").read_text(encoding="utf-8"))
    by_id = {d["id"]: d for d in manifest}
    aliases_data = json.loads((DOCS_DIR / "index" / "aliases.json").read_text(encoding="utf-8"))
    split_prefixes = set(aliases_data.get("splitPrefixes", []))
    aliases = aliases_data.get("aliases", [])

    q_low = query.lower()
    terms = tokenize_query(query)

    # Alias boost per document ID
    doc_boost: dict[str, float] = defaultdict(float)
    for rule in aliases:
        matched = False
        for phrase in rule.get("terms", []):
            if re.search(r"\b" + re.escape(phrase.lower()) + r"\b", q_low):
                matched = True
                break
        if matched:
            for did in rule.get("docIds", []):
                doc_boost[did] += float(rule.get("boost", 3.0))

    # Load only the shards needed for query terms
    shard_cache: dict[str, dict[str, list[Any]]] = {}
    chunk_scores: dict[tuple[str, str, int], float] = defaultdict(float)
    chunk_hits: dict[tuple[str, str, int], int] = defaultdict(int)

    synonyms = aliases_data.get("synonyms", {})
    weighted_terms: dict[str, float] = {}
    for term in terms:
        weighted_terms[term] = 1.0
        for syn in synonyms.get(term, []):
            if syn not in weighted_terms:
                weighted_terms[syn] = 0.65
    for phrase, syns in synonyms.items():
        if "-" in phrase and phrase in q_low:
            for syn in syns:
                if syn not in weighted_terms:
                    weighted_terms[syn] = 0.65

    for term, mult in weighted_terms.items():
        p2 = term[:2]
        shard_name = (f"{term[:3]}.json" if (p2 in split_prefixes and len(term) >= 3) else f"{p2}.json")
        if shard_name not in shard_cache:
            spath = DOCS_DIR / "index" / shard_name
            shard_cache[shard_name] = json.loads(spath.read_text(encoding="utf-8")) if spath.exists() else {}
        postings = shard_cache[shard_name].get(term, [])
        for doc_id, chunk_file, chunk_idx, weight in postings:
            key = (doc_id, chunk_file, chunk_idx)
            chunk_scores[key] += float(weight) * mult
            if mult >= 0.9:
                chunk_hits[key] += 1

    # Combine BM25 score, multi-term coverage bonus, alias boost, and master-over-amendment tie-break
    ranked = []
    n_terms = max(1, len(set(terms)))
    for key, base_score in chunk_scores.items():
        doc_id, chunk_file, chunk_idx = key
        doc_meta = by_id.get(doc_id, {})
        kind = doc_meta.get("kind", "master")
        coverage_mult = 1.0 + 0.35 * (chunk_hits[key] / n_terms)
        alias_add = doc_boost.get(doc_id, 0.0)
        # Prefer consolidated master text over short amending notices unless amendment scores higher
        kind_mult = 1.0 if kind in ("master", "report") else (0.85 if kind == "faq" else 0.72)
        final_score = (base_score * coverage_mult + alias_add) * kind_mult
        ranked.append((final_score, doc_id, chunk_file, chunk_idx))

    ranked.sort(key=lambda x: x[0], reverse=True)
    top_candidates = ranked[:top_k]

    # Fetch only the needed chunk files
    file_cache: dict[str, list[dict[str, Any]]] = {}
    results = []
    for score, doc_id, chunk_file, chunk_idx in top_candidates:
        if chunk_file not in file_cache:
            file_cache[chunk_file] = json.loads((DOCS_DIR / "chunks" / chunk_file).read_text(encoding="utf-8"))
        ch = file_cache[chunk_file][chunk_idx]
        results.append({
            "score": round(score, 2),
            "docId": doc_id,
            "title": by_id.get(doc_id, {}).get("title", ""),
            "para": ch["para"],
            "chapter": ch.get("chapter", ""),
            "heading": ch.get("heading", ""),
            "chunkId": ch["id"],
            "snippet": ch["text"][:220].replace("\n", " "),
        })
    return results


def main() -> None:
    queries = sys.argv[1:] if len(sys.argv) > 1 else TEST_QUESTIONS
    all_out = []
    for q in queries:
        res = search(q, top_k=5)
        all_out.append({"query": q, "results": res})
        print(f"=== {q} ===")
        for i, r in enumerate(res, 1):
            print(f"  {i}. [{r['docId']} para {r['para']}] (score={r['score']}) {r['heading'] or r['chapter'][:50]} :: {r['snippet'][:120]}")
    Path("/tmp/rbi_cache").mkdir(parents=True, exist_ok=True)
    Path("/tmp/rbi_cache/test_queries.json").write_text(
        json.dumps(all_out, indent=2, ensure_ascii=False), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
