# Gullak RBI original texts library

This public repository holds clean, verbatim text of Reserve Bank of India (RBI) documents for Gullak (`gullak.co.in`), along with a static sharded search index served through GitHub Pages.

## What is in `docs/`

- `docs/manifest.json`: document index with RBI ID, kind (`master`, `amendment`, `faq`, or `report`), parent Master Direction ID, title, RBI reference number, as-on date, source URL, character count, and chunk file list.
- `docs/text/<id>.txt`: full cleaned text of each document with RBI wording unchanged.
- `docs/chunks/<id>-<n>.json`: paragraph-level chunks (about 30 chunks per file, capped at 2,000 characters per chunk).
- `docs/index/<aa>.json` (or `<aaa>.json` for large prefixes): BM25-weighted inverted index shards, each under 150 KB, plus `docs/index/aliases.json` for regulatory aliases and synonyms.
- `docs/pdf/`: original RBI PDF copies when `rbidocs.rbi.org.in` serves them without a bot challenge.

Current slice 1 build: 91 documents (37 UCB Master Directions including Priority Sector Lending ID 12799, 41 separate amending Directions, 12 official RBI FAQs linked to their parent Directions, and the 2025 RBI FREE-AI Committee Report), 3767 chunks, and 665 index shards. Total `docs/` size is 11.97 MB.

## Sources

All documents come directly from `rbi.org.in`:

- UCB Master Directions: `https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=<id>`
- Amending Directions: `https://www.rbi.org.in/scripts/Fs_AmendmentDirections.aspx` and `https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=<id>&Mode=0`
- FREE-AI Committee Report (2025): `https://rbi.org.in/scripts/PublicationReportDetails.aspx?ID=1306`

## Updates and checks

- ``tools/rebuild.workflow.yml` (copy to `.github/workflows/rebuild.yml` in the GitHub web UI because the runner token lacks `workflow` scope)` runs once a day at 02:00 UTC (07:30 IST) and can be triggered manually. It fetches the RBI pages, rebuilds `docs/`, checks integrity, and commits only when files change.
- Run `python3 tools/check.py` to verify that every manifest entry has its text file, chunk files, and index shard references, and that all size limits hold.
- Run `python3 tools/search.py` to test offline BM25 and alias retrieval against the 10 benchmark questions.

## Earlier catalog

`catalog.json` and `scripts/` from the initial repository setup remain untouched at the repository root.