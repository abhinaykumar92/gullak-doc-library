#!/usr/bin/env python3
"""Offline tests for footnote stripping, paragraph IDs, FAQ counts, and search."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TOOLS_DIR.parent
DOCS_DIR = REPO_ROOT / "docs"
sys.path.insert(0, str(TOOLS_DIR))

from build_library import chunk_direction, chunk_faq, strip_footnote_marks  # noqa: E402
from search import search  # noqa: E402


class TestFootnoteAndParagraphParsing(unittest.TestCase):
    def test_strip_single_and_multiline_footnotes(self) -> None:
        lines = [
            "9[7A. First line of amended text.",
            "(1) subclause inside footnote.",
            "End of amended text.]",
            "8. Unchanged paragraph.",
        ]
        cleaned, line_fns = strip_footnote_marks(lines)
        self.assertEqual(cleaned[0], "7A. First line of amended text.")
        self.assertEqual(cleaned[2], "End of amended text.")
        self.assertEqual(cleaned[3], "8. Unchanged paragraph.")
        self.assertEqual(line_fns[0], ["9"])
        self.assertEqual(line_fns[1], ["9"])
        self.assertEqual(line_fns[2], ["9"])
        self.assertEqual(line_fns[3], [])

    def test_strip_keeps_nested_brackets(self) -> None:
        lines = ["3[53A. Text with [nested note] inside.]"]
        cleaned, line_fns = strip_footnote_marks(lines)
        self.assertEqual(cleaned[0], "53A. Text with [nested note] inside.")
        self.assertEqual(line_fns[0], ["3"])

    def test_alphanumeric_para_ids_and_footnote_field(self) -> None:
        text = (
            "Chapter III - Statutory Restrictions\n"
            "7. Base paragraph seven.\n"
            "9[7A. Prohibited loans to directors.\n"
            "7B. Clarifications on Section 20.]\n"
            "14G. Relatives of directors.\n"
            "14H. Firms and companies.\n"
            "14M. Maintaining list of related persons.\n"
        )
        chunks, _ = chunk_direction("13025", text)
        by_para = {c["para"]: c for c in chunks}
        for pid in ("7", "7A", "7B", "14G", "14H", "14M"):
            self.assertIn(pid, by_para)
        self.assertEqual(by_para["7A"].get("footnote"), "9")
        self.assertEqual(by_para["7B"].get("footnote"), "9")
        self.assertNotIn("footnote", by_para["7"])
        self.assertTrue(by_para["7A"]["text"].startswith("7A. Prohibited loans"))
        self.assertFalse(by_para["7B"]["text"].endswith("]"))


class TestOfflineParagraphSearch(unittest.TestCase):
    def assert_in_top_k(self, query: str, doc_id: str, para: str, k: int = 3) -> None:
        results = search(query, top_k=k)
        hits = [(r["docId"], r["para"]) for r in results]
        self.assertIn(
            (doc_id, para),
            hits,
            f"Query {query!r} did not return ({doc_id}, {para}) in top {k}: {hits}",
        )

    def test_required_13025_queries(self) -> None:
        self.assert_in_top_k("7A director firms companies", "13025", "7A", k=3)
        self.assert_in_top_k("14G relatives of directors", "13025", "14G", k=3)
        self.assert_in_top_k("14H", "13025", "14H", k=3)

    def test_five_other_direction_paragraph_queries(self) -> None:
        self.assert_in_top_k("9A resolution policy calamities", "13018", "9A", k=3)
        self.assert_in_top_k("53A resolution plan Standard", "13019", "53A", k=3)
        self.assert_in_top_k("113A interest income recognition", "13019", "113A", k=3)
        self.assert_in_top_k("88A calamity affected branches", "13013", "88A", k=3)
        self.assert_in_top_k("17A director continuous tenure", "13032", "17A", k=3)


class TestFaqCounts(unittest.TestCase):
    def test_fixed_faq_item_counts(self) -> None:
        expected = {
            "faq-153": 37,
            "faq-103": 12,
            "faq-129": 20,
            "faq-75": 27,
            "faq-165": 7,
            "faq-166": 6,
            "faq-137": 22,
        }
        manifest = json.loads((DOCS_DIR / "manifest.json").read_text(encoding="utf-8"))
        by_id = {m["id"]: m for m in manifest}
        for fid, want in expected.items():
            raw = (DOCS_DIR / "text" / f"{fid}.txt").read_text(encoding="utf-8")
            _, cov = chunk_faq(fid, raw.strip(), has_pages="\f" in raw)
            self.assertEqual(cov["questionsFound"], want, f"{fid} parsed count mismatch")
            self.assertEqual(by_id[fid].get("items"), want, f"{fid} manifest items mismatch")


if __name__ == "__main__":
    unittest.main(verbosity=2)
