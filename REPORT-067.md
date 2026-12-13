# Task 067 report: paragraph numbers and FAQ counts in the RBI library

## Summary of changes

`tools/build_library.py` now strips RBI footnote markers (`<digits>[` at the start of a line and its matching closing `]`) before paragraph chunking and stores the footnote number in a `footnote` field on each affected chunk. All RBI words stay unchanged.

`tools/build_library.py` also splits collapsed single-line RBI FAQ text into sequential questions (`1.`, `2.`, `3.`, ...) before counting and chunking, stores the question count in `items` on each FAQ entry in `docs/manifest.json`, and includes `chunk["para"]` in the indexed tokens and title-boost terms so alphanumeric paragraph IDs such as `7A`, `7B`, `14G`, `14H`, and `14M` rank accurately.

Rebuild and verification results after running `python3 tools/build_library.py --from-text`, `python3 tools/check.py`, and `python3 tools/test_search.py`:

- Manifest entries verified: 91 (37 Master Directions, 41 amending Directions, 12 FAQs, 1 report).
- Total chunks: 3,862 (up from 3,767).
- Search shards: 685 under `docs/index/`. Biggest shard is `cha.json` at 137,324 bytes (134.1 KB, under the 150 KB limit).
- Manifest size: `docs/manifest.json` is 47,236 bytes (46.1 KB, under the 60 KB limit).
- `docs/` total size: 12.06 MB (2 PDFs intact).
- `python3 tools/check.py`: passed with 0 errors.
- `python3 tools/test_search.py`: 6 of 6 tests passed offline.

## Paragraph IDs that changed form and changed chunk counts

Across the library, 14 documents changed (7 Master Directions with start-of-line footnote marks and 7 FAQs with single-line collapsed questions). In total, 317 chunks changed (144 added, 44 removed, 129 modified). 118 chunks now carry a `footnote` field.

Master Direction paragraph IDs that changed form:

| Doc ID | Old form | New `para` ID | Footnote | What happened |
| --- | --- | --- | --- | --- |
| 13025 | Swallowed into `13025:7` as `9[7A.` | `7A` | `9` | Separated into `13025:7A` with `9[` removed |
| 13018 | Swallowed into `13018:9#1`/`9#2` as `4[9A.` | `9A` | `4` | Separated into `13018:9A` with `4[` and closing `]` removed |
| 13018 | Swallowed into `13018:9#2` as `5[9B.` | `9B` | `5` | Separated into `13018:9B` with `5[` and closing `]` removed |
| 13019 | Swallowed into `13019:53` as `3[53A.` | `53A` | `3` | Separated into `13019:53A` with `3[` removed |
| 13019 | Stranded in `13019:0~4` as `5[113A.` | `113A` | `5` | Separated into `13019:113A` with `5[` removed |

Two orphan footnote-only chunks were also removed: `13025:0~2` (`10[A. *****`, now parsed as a subheading) and `13028:0~6` (a lone closing `]`).

Paragraph IDs with letters such as `7A`, `7B`, `14G`, `14H`, and `14M` in `13025` are stored in `docs/chunks/*.json` with their full alphanumeric form (`"para": "7A"`, `"para": "14G"`, etc.). `docs/manifest.json` stores document-level metadata (`chunkFiles`, `items` for FAQs) and does not store per-paragraph numeric IDs, so no form mismatch exists between `docs/chunks/*.json` and `docs/manifest.json`.

Changed chunks by document:

| Doc ID | Kind | Old chunks | New chunks | Added | Removed | Modified | Chunks with `footnote` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 13013 | master | 363 | 363 | 0 | 0 | 5 | 4 |
| 13016 | master | 88 | 88 | 0 | 0 | 9 | 9 |
| 13018 | master | 164 | 165 | 3 | 2 | 42 | 42 |
| 13019 | master | 131 | 132 | 2 | 1 | 10 | 11 |
| 13025 | master | 107 | 106 | 1 | 2 | 51 | 47 |
| 13028 | master | 241 | 240 | 0 | 1 | 6 | 4 |
| 13030 | master | 117 | 117 | 0 | 0 | 1 | 1 |
| faq-153 | faq | 12 | 39 | 39 | 12 | 0 | 0 |
| faq-103 | faq | 4 | 13 | 13 | 4 | 0 | 0 |
| faq-129 | faq | 4 | 21 | 21 | 4 | 0 | 0 |
| faq-75 | faq | 6 | 28 | 28 | 6 | 0 | 0 |
| faq-165 | faq | 5 | 9 | 8 | 4 | 0 | 0 |
| faq-166 | faq | 3 | 7 | 6 | 2 | 0 | 0 |
| faq-137 | faq | 12 | 24 | 23 | 11 | 0 | 0 |

## FAQ counts

All 7 affected FAQ files (`faq-153`, `faq-103`, `faq-129`, `faq-75`, `faq-165`, `faq-166`, `faq-137`) had their entire body collapsed onto line 5 of `docs/text/<id>.txt` when extracted from RBI's HTML tables. Because `chunk_faq` only matched question markers at the start of a line (`^`), the 4 files whose line 5 began with `(Updated as on ...) 1.` returned 0 questions, and the 3 files whose line 5 began with `1.` matched only `Q1`.

`split_inline_faq_line` in `tools/build_library.py` scans collapsed lines for sequential question numbers (`1.`, `2.`, `3.`, ...) while skipping inline cross-references such as `Para 19.` or `Para 44.`.

True question counts for all 12 FAQ documents:

| Doc ID | Title | Old count | True count | Chunks |
| --- | --- | ---: | ---: | ---: |
| faq-153 | FAQs on Reserve Bank - Integrated Ombudsman Scheme, 2026 | 0 | 37 | 39 |
| faq-103 | FAQs on Card Transactions | 0 | 12 | 13 |
| faq-129 | FAQs on Device based Tokenisation - Card Transactions | 0 | 20 | 21 |
| faq-75 | FAQs on ATM/White Label ATM | 0 | 27 | 28 |
| faq-165 | FAQs on Depositor Education and Awareness (DEA) Fund Scheme, 2014 | 1 | 7 | 9 |
| faq-166 | FAQs on UDGAM Portal | 1 | 6 | 7 |
| faq-137 | FAQs on Resolution Framework for Covid-19 related stress | 1 | 22 | 24 |
| faq-87 | FAQs on Priority Sector Lending (PSL) | 40 | 40 | 41 |
| faq-84 | FAQs on Micro, Small and Medium Enterprises | 26 | 26 | 27 |
| faq-64 | FAQs on Deposit Insurance | 17 | 17 | 20 |
| faq-fraud-2025 | FAQs on Master Directions on Fraud Risk Management in Regulated Entities (REs), 2024 | 6 | 6 | 7 |
| faq-cards-md | FAQs on Master Direction - Credit Card and Debit Card - Issuance and Conduct Directions, 2022 | 17 | 17 | 19 |

## Offline search checks (`tools/test_search.py`)

All 8 paragraph-number queries return the target paragraph at rank 1 (well inside top 3):

| Query | Target | Rank | Score |
| --- | --- | ---: | ---: |
| `7A director firms companies` | `13025` para `7A` | 1 | 33.21 |
| `14G relatives of directors` | `13025` para `14G` | 1 | 46.63 |
| `14H` | `13025` para `14H` | 1 | 27.20 |
| `9A resolution policy calamities` | `13018` para `9A` | 1 | 27.72 |
| `53A resolution plan Standard` | `13019` para `53A` | 1 | 48.09 |
| `113A interest income recognition` | `13019` para `113A` | 1 | 60.45 |
| `88A calamity affected branches` | `13013` para `88A` | 1 | 58.89 |
| `17A director continuous tenure` | `13032` para `17A` | 1 | 20.61 |

## Numbering gaps check across all 37 Master Directions

All 37 Master Directions have 0 numbering gaps. (`13203` is a short notification-style guideline with no numbered paragraphs.)

| Doc ID | Numbered paras | Max para num | Missing count | Chunks |
| --- | ---: | ---: | ---: | ---: |
| 12799 | 30 | 30 | 0 | 105 |
| 13011 | 63 | 63 | 0 | 69 |
| 13012 | 94 | 94 | 0 | 110 |
| 13013 | 330 | 330 | 0 | 363 |
| 13014 | 82 | 82 | 0 | 126 |
| 13015 | 13 | 13 | 0 | 13 |
| 13016 | 27 | 27 | 0 | 88 |
| 13017 | 24 | 24 | 0 | 33 |
| 13018 | 120 | 120 | 0 | 165 |
| 13019 | 117 | 117 | 0 | 132 |
| 13020 | 68 | 68 | 0 | 69 |
| 13021 | 164 | 164 | 0 | 173 |
| 13022 | 13 | 13 | 0 | 13 |
| 13023 | 61 | 61 | 0 | 63 |
| 13024 | 30 | 30 | 0 | 34 |
| 13025 | 64 | 64 | 0 | 106 |
| 13026 | 41 | 41 | 0 | 60 |
| 13027 | 97 | 97 | 0 | 108 |
| 13028 | 214 | 214 | 0 | 240 |
| 13029 | 45 | 45 | 0 | 53 |
| 13030 | 33 | 33 | 0 | 117 |
| 13031 | 54 | 54 | 0 | 71 |
| 13032 | 42 | 42 | 0 | 84 |
| 13033 | 47 | 47 | 0 | 52 |
| 13034 | 14 | 14 | 0 | 18 |
| 13036 | 22 | 22 | 0 | 23 |
| 13203 | 0 | 0 | 0 | 2 |
| 13204 | 85 | 85 | 0 | 90 |
| 13610 | 60 | 60 | 0 | 65 |
| 13611 | 29 | 29 | 0 | 32 |
| 13612 | 33 | 33 | 0 | 41 |
| 13613 | 63 | 63 | 0 | 64 |
| 13614 | 59 | 59 | 0 | 60 |
| 13615 | 73 | 73 | 0 | 80 |
| 13616 | 183 | 183 | 0 | 195 |
| 13617 | 29 | 29 | 0 | 31 |
| 13618 | 42 | 42 | 0 | 43 |

## Live comparison against rbi.org.in

Fetched `BS_ViewMasDirections.aspx?id=13025` and `BS_ViewMasDirections.aspx?id=13030` live from `rbi.org.in` on 2026-12-13 (both returned HTTP 200) and compared all three target paragraphs word for word against the stored chunk text:

1. `13025` paragraph `7A` (140 words, 789 chars): exact word-for-word match with live `rbi.org.in`. On `rbi.org.in`, RBI prefixes this paragraph with superscript `9[`; the stored chunk removes `9[` from `text` and keeps `"footnote": "9"`.
2. `13025` paragraph `14G` (41 words, 265 chars): exact word-for-word match with live `rbi.org.in`. Stored chunk has `"para": "14G"` and `"footnote": "11"`.
3. `13030` paragraph `27` (188 words, 1,114 chars): exact word-for-word match with live `rbi.org.in`. Note that the next section title (`C Protection of investors in regulatory capital instruments`, which has no period after `C`) sits on the trailing line of chunk `13030:27`, matching the raw extraction.

## Reviewer must check live

Open these three paragraphs on `rbi.org.in` and verify them word for word against `docs/chunks/`:

1. Credit Risk Management (`13025`), Paragraph `7A` (Section 20(1)(b) prohibition on loans to directors and related firms): https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13025
   Stored chunk `13025:7A` (`footnote: "9"`): `7A. In terms of Section 20(1)(b) of the Banking Regulation Act, 1949, read with Section 56 of the Act ibid, banks are prohibited from entering into any commitment for granting any loans or advances to or on behalf of:`
2. Credit Risk Management (`13025`), Paragraph `14G` (Prohibition on lending to relatives of directors): https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13025
   Stored chunk `13025:14G` (`footnote: "11"`): `14G. UCBs categorised under Tier I, Tier II, and Tier III shall not undertake any lending transaction with the relatives of directors except credit facility fully secured by government securities, life insurance policies or fixed deposit standing in their own name.`
3. Capital Adequacy (`13030`), Paragraph `27` (Restriction on withdrawing or reducing share capital): https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13030
   Stored chunk `13030:27`: `27. In terms of section 12(2)(ii) read with section 56 of the BR Act, 1949, a UCB shall not withdraw or reduce its share capital, except to the extent and subject to such conditions as the Reserve Bank may specify in this behalf.`
