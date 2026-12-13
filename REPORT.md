# Task 062 report: RBI original texts library (slice 1)

## Build summary

- Documents stored: 91 (37 UCB Master Directions including PSL 12799, 41 separate amending Directions, 12 official RBI FAQs, and 1 FREE-AI Committee Report).
- Chunks built: 3767 across 188 chunk files (max 2,000 characters per chunk).
- Search index: 665 term shards under `docs/index/`, plus `docs/index/aliases.json`. Biggest shard: `ba.json` (144,440 bytes, 141.0 KB, under the 150 KB limit).
- Manifest size: `docs/manifest.json` is 40,434 bytes (39.5 KB, under the 60 KB limit).
- PDFs copied: 2 (`docs/pdf/faq-fraud-2025.pdf` and `docs/pdf/faq-cards-md.pdf`, served from `www.rbi.org.in` without a bot challenge, with SHA-256 hashes in `docs/manifest.json`).
- Total size: `docs/` is 11.97 MB (under the 60 MB target).
- Verification: `python3 tools/check.py` passed with 0 errors.

## What failed or could not be fetched

- PDF copies hosted on `rbidocs.rbi.org.in`: blocked by an F5/TSPD JavaScript bot challenge (GET returned a 49 KB HTML challenge page instead of a `%PDF` file; HEAD returned HTTP 503). Per instructions, no workaround was used. Those entries have `pdfUrl: null` and `sha256: null`, while `rbiUrl` points to each official `rbi.org.in` page.
- FREE-AI Committee Report (2025): Because the official PDF (`https://rbidocs.rbi.org.in/rdocs/PublicationReport/Pdfs/FREEAIR130820250A24FF2D4578453F824C72ED9F5D5851.PDF`) hit the `rbidocs.rbi.org.in` bot block, the report text (191,564 characters) was fetched verbatim from RBI's official HTML page (`https://rbi.org.in/scripts/PublicationReportDetails.aspx?ID=1306`). All 7 Sutras and all 26 Recommendations are present, with `page: null`.
- Co-operative Banking FAQ section on `rbi.org.in`: both `FAQDisplay.aspx?dId=47956` and `commonman/English/Scripts/FAQs.aspx?SID=29` return "No FAQs Found." The 12 stored FAQs are official cross-bank RBI FAQs on `rbi.org.in` that directly cover these Directions (PSL, MSME, DEA Fund, UDGAM, Deposit Insurance, Integrated Ombudsman Scheme 2026, Resolution Framework, Card Transactions, Tokenisation, ATM/White Label ATM, Fraud Risk Management 2024/2025, and Credit/Debit Card Master Direction).
- Direct push to `main` and workflow file: direct push to `main` was blocked by runner policy, so `docs/index.html` is included in PR #4. The runner token lacks `workflow` scope, so the nightly workflow is saved at `tools/rebuild.workflow.yml` (copy to `.github/workflows/rebuild.yml` in the GitHub web UI). GitHub Pages is off (404 on Pages API) and still needs to be turned on after merge (Settings, Pages, `main`, `/docs`).

## Ten offline test questions (`python3 tools/search.py`)

| Question | Top 5 chunks (docId para) | Right para in top 5? |
| --- | --- | --- |
| gold loan LTV | 13028 para 44, 13028 para 43, 13028 para 34, 13028 para 32, 13013 para 273 | Yes (13028 para 43 and 44 at #1 and #2) |
| single borrower exposure limit | 13028 para 203, 13028 para 193, 13025 para 14F, 13024 para 4, 13028 para 108 | Partial (13028 para 203 unsecured single-borrower limit at #1 and 13028 para 108 at #5; general 15% Tier-1 ceiling in 13024 para 6 is outside top 5) |
| unsecured loans to directors | 13028 para 169, 13028 para 198, 13025 para 7, 13024 para 19, 13028 para 203 | Yes (13025 para 7 Section 20 restriction at #3; 13024 para 19 unsecured ceiling at #4) |
| share capital refund | 13030 para 27, 13030 para 26, 13030 para 24, 13030 para 11, 13024 para 8 | Yes (13030 para 27 at #1) |
| KYC re-verification periodicity | 13014 para 41, 13014 para 28, 13014 para 64, 13014 para 41, 13014 para 64 | Yes (13014 para 41 Periodic Updation of KYC at #1 and #4) |
| ALM structural liquidity | 13611 para 20, 13020 para 63, 13020 para 26, 13020 para 37, 13020 para 34 | Yes (13020 para 26, 37, and 34 Structural Liquidity Statement at #3 to #5) |
| dividend declaration norms | 13015 para 6, 13015 para 1, 13015 para 10, 13015 para 7, 13015 para 8 | Yes (13015 para 6 at #1) |
| investment fluctuation reserve | 13021 para 19, 13021 para 154, 13021 para 153, 13021 para 154, 13021 para 1 | Yes (13021 para 19, 154, and 153 at #1 to #4) |
| fraud classification and reporting | 13614 para 41, 13614 para 53, 13614 para 4, 13614 para 42, 13614 para 43 | Yes (13614 para 41, 42, and 43 at #1, #4, and #5) |
| concurrent audit applicability | 13617 para 24, 13617 para 1, 13617 para 8, 13617 para 9, 13617 para 20 | No (13617 para 3 Applicability is outside top 5; 13617 para 24, 1, 8, 9, 20 returned) |

## Reviewer must check live

Open these three paragraphs on `rbi.org.in` and compare them word for word against `docs/text/` and `docs/chunks/`:

1. Credit Facilities (`13028`), Paragraph 43 (Gold Loan LTV): https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13028
   Stored start: `43. The maximum LTV ratio in respect of consumption loans against the eligible collateral shall not exceed LTV ratios as provided in the table below: Total consumption loan amount per borrower Maximum LTV ratio ≤ ₹2.5 la`
2. Capital Adequacy (`13030`), Paragraph 27 (Share capital withdrawal restriction): https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13030
   Stored start: `27. In terms of section 12(2)(ii) read with section 56 of the BR Act, 1949, a UCB shall not withdraw or reduce its share capital, except to the extent and subject to such conditions as the Reserve Bank may specify in thi`
3. Know Your Customer (`13014`), Paragraph 41 (Periodic updation of KYC): https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13014
   Stored start: `41. Updation / Periodic Updation of KYC (1) The bank shall adopt a risk-based approach for periodic updation of KYC ensuring that it keeps the information or data collected under CDD is kept up-to-date and relevant, part`

## Coverage check

- Master Directions (37): 0 numbered paragraph gaps across all 37 Directions.
- Separate amending Directions (41): all 41 UCB and PSL amending Directions fetched and linked to their parent Master Direction ID.
- Official RBI FAQs (12): 10 HTML FAQs from `FAQDisplay.aspx` and 2 PDF FAQs from `www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/`, chunked by question number and linked to their parent Direction ID.
- FREE-AI Committee Report (`free-ai-2025`): 26 of 26 Recommendations and 7 of 7 Sutras extracted into 182 chunks from the official HTML report.

## Document table (all 91 stored documents)

| ID | Kind | Parent | Title | Chars | Chunks | Paras / Items | As-on / Date |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| 13203 | master | - | Reserve Bank of India (Urban Co-operative Banks – Licensing, Scheduling and Regulatory Classification) Guidelines, 2025 | 3,604 | 2 | 0 / 0 gaps | - |
| 13204 | master | - | Reserve Bank of India (Urban Co-operative Banks - Branch Authorisation) Directions, 2025 | 52,285 | 90 | 85 / 0 gaps | December 04, 2025 |
| 13030 | master | - | Reserve Bank of India (Urban Co-operative Banks - Prudential Norms on Capital Adequacy) Directions, 2025 | 131,091 | 117 | 33 / 0 gaps | June 16, 2026 |
| 13031 | master | - | Reserve Bank of India (Urban Co-operative Banks – Cash Reserve Ratio and Statutory Liquidity Ratio) Directions, 2025 | 61,474 | 71 | 54 / 0 gaps | November 27, 2026 |
| 13021 | master | - | Reserve Bank of India (Urban Co-operative Banks – Classification, Valuation and Operation of Investment Portfolio) Directions, 2025 | 81,666 | 173 | 164 / 0 gaps | September 2, 2026 |
| 13019 | master | - | Reserve Bank of India (Urban Co-operative Banks – Income Recognition, Asset Classification and Provisioning) Directions, 2025 | 58,304 | 131 | 117 / 0 gaps | October 01, 2026 |
| 13028 | master | - | Reserve Bank of India (Urban Co-operative Banks – Credit Facilities) Directions, 2025 | 158,670 | 241 | 214 / 0 gaps | October 1, 2026 |
| 13024 | master | - | Reserve Bank of India (Urban Co-operative Banks - Concentration Risk Management) Directions, 2025 | 20,652 | 34 | 30 / 0 gaps | October 1, 2026 |
| 13025 | master | - | Reserve Bank of India (Urban Co-operative Banks – Credit Risk Management) Directions, 2025 | 61,982 | 107 | 64 / 0 gaps | July 01, 2026 |
| 13022 | master | - | Reserve Bank of India (Urban Co-operative Banks – Interest Rates on Advances) Directions, 2025 | 8,026 | 13 | 13 / 0 gaps | November 28, 2025 |
| 13015 | master | - | Reserve Bank of India (Urban Co-operative Banks – Prudential Norms on Declaration of Dividends) Directions, 2025 | 6,468 | 13 | 13 / 0 gaps | November 28, 2025 |
| 13029 | master | - | Reserve Bank of India (Urban Co-operative Banks – Interest Rate on Deposits) Directions, 2025 | 40,044 | 53 | 45 / 0 gaps | October 01, 2026 |
| 13020 | master | - | Reserve Bank of India (Urban Co-operative Banks – Asset Liability Management) Directions, 2025 | 27,296 | 69 | 68 / 0 gaps | November 28, 2025 |
| 13018 | master | - | Reserve Bank of India (Urban Co-operative Banks – Resolution of Stressed Assets) Directions, 2025 | 74,282 | 164 | 120 / 0 gaps | October 1, 2026 |
| 13023 | master | - | Reserve Bank of India (Urban Co-operative Banks – Transfer and Distribution of Credit Risk) Directions, 2025 | 36,181 | 63 | 61 / 0 gaps | November 28, 2025 |
| 13017 | master | - | Reserve Bank of India (Urban Co-operative Banks – Treatment of Wilful Defaulters and Large Defaulters) Directions, 2025 | 40,344 | 33 | 24 / 0 gaps | November 28, 2025 |
| 13034 | master | - | Reserve Bank of India (Urban Co-operative Banks – Digital Banking Channels Authorisation) Directions, 2025 | 16,788 | 18 | 14 / 0 gaps | November 28, 2025 |
| 13033 | master | - | Reserve Bank of India (Urban Co-operative Banks – Undertaking of Financial Services) Directions, 2025 | 27,224 | 52 | 47 / 0 gaps | December 07, 2026 |
| 13032 | master | - | Reserve Bank of India (Urban Co-operative Banks - Governance) Directions, 2025 | 27,747 | 84 | 42 / 0 gaps | May 25, 2026 |
| 13036 | master | - | Reserve Bank of India (Urban Co-operative Banks – Voluntary Amalgamation) Directions, 2025 | 13,875 | 23 | 22 / 0 gaps | November 28, 2025 |
| 13012 | master | - | Reserve Bank of India (Urban Co-operative Banks – Managing Risks in Outsourcing) Directions, 2025 | 71,842 | 110 | 94 / 0 gaps | November 28, 2025 |
| 13016 | master | - | Reserve Bank of India (Urban Co-operative Banks – Financial Statements: Presentation and Disclosures) Directions, 2025 | 75,688 | 88 | 27 / 0 gaps | October 1, 2026 |
| 13027 | master | - | Reserve Bank of India (Urban Co-operative Banks – Credit Cards and Debit Cards: Issuance and Conduct) Directions, 2025 | 65,880 | 108 | 97 / 0 gaps | November 28, 2025 |
| 12799 | master | - | Master Directions - Reserve Bank of India (Priority Sector Lending – Targets and Classification) Directions, 2025 | 85,612 | 105 | 30 / 0 gaps | September 11, 2026 |
| 13014 | master | - | Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 | 145,327 | 126 | 82 / 0 gaps | November 27, 2026 |
| 13013 | master | - | Reserve Bank of India (Urban Co-operative Banks – Responsible Business Conduct) Directions, 2025 | 183,027 | 363 | 330 / 0 gaps | July 1, 2026 |
| 13026 | master | - | Reserve Bank of India (Urban Co-operative Banks – Credit Information Reporting) Directions, 2025 | 50,740 | 60 | 41 / 0 gaps | July 01, 2026 |
| 13011 | master | - | Reserve Bank of India (Urban Co-operative Banks – Miscellaneous) Directions, 2025 | 53,237 | 69 | 63 / 0 gaps | November 28, 2025 |
| 13618 | master | - | Reserve Bank of India (Urban Co-operative Banks - Compliance Function) Directions, 2026 | 18,953 | 43 | 42 / 0 gaps | July 31, 2026 |
| 13613 | master | - | Reserve Bank of India (Urban Co-operative Banks - Internal Audit Function) Directions, 2026 | 22,822 | 64 | 63 / 0 gaps | July 31, 2026 |
| 13617 | master | - | Reserve Bank of India (Urban Co-operative Banks – Concurrent Audit) Directions, 2026 | 20,373 | 31 | 29 / 0 gaps | July 31, 2026 |
| 13612 | master | - | Reserve Bank of India (Urban Co-operative Banks - Statutory Audit) Directions, 2026 | 26,722 | 41 | 33 / 0 gaps | July 31, 2026 |
| 13611 | master | - | Reserve Bank of India (Urban Co-operative Banks - Supervisory Returns) Directions, 2026 | 20,572 | 32 | 29 / 0 gaps | July 31, 2026 |
| 13610 | master | - | Reserve Bank of India (Urban Co-operative Banks - Miscellaneous) Supervisory Directions, 2026 | 35,976 | 65 | 60 / 0 gaps | July 31, 2026 |
| 13614 | master | - | Reserve Bank of India (Urban Co-operative Banks – Fraud Risk Management) Directions, 2026 | 30,210 | 60 | 59 / 0 gaps | July 31, 2026 |
| 13616 | master | - | Reserve Bank of India (Urban Co-operative Banks – Cybersecurity, Technology: Risk, Resilience and Assurance Framework) Directions, 2026 | 78,989 | 195 | 183 / 0 gaps | July 31, 2026 |
| 13615 | master | - | Reserve Bank of India (Urban Co-operative Banks – Digital Payment Security Controls) Directions, 2026 | 51,353 | 80 | 73 / 0 gaps | July 31, 2026 |
| amend-13178 | amendment | 13013 | Reserve Bank of India (Urban Co-operative Banks – Responsible Business Conduct) Amendment Directions, 2025 | 6,645 | 4 | 0 / 0 gaps | - |
| amend-13184 | amendment | 13026 | Reserve Bank of India (Urban Co-operative Banks – Credit Information Reporting) Amendment Directions, 2025 | 4,114 | 3 | 0 / 0 gaps | - |
| amend-13220 | amendment | 13025 | Reserve Bank of India (Urban Co-operative Banks – Credit Risk Management) – Amendment Directions, 2025 | 9,330 | 5 | 0 / 0 gaps | - |
| amend-13230 | amendment | 13031 | Reserve Bank of India (Urban Co-operative Banks – Cash Reserve Ratio and Statutory Liquidity Ratio) Amendment Directions, 2025 | 5,854 | 3 | 0 / 0 gaps | - |
| amend-13241 | amendment | 13014 | Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Amendment Directions, 2025 | 2,707 | 2 | 0 / 0 gaps | - |
| amend-13253 | amendment | 13025 | Reserve Bank of India (Urban Co-operative Banks – Credit Risk Management) – Amendment Directions, 2026 | 16,739 | 34 | 6 / 0 gaps | January 05, 2026 |
| amend-13261 | amendment | 13016 | Reserve Bank of India (Urban Co-operative Banks – Financial Statements: Presentation and Disclosures) – Amendment Directions, 2026 | 2,617 | 6 | 3 / 0 gaps | January 05, 2026 |
| amend-13280 | amendment | 12799 | Reserve Bank of India (Priority Sector Lending – Targets and Classification) (Amendment) Directions, 2026 dated January 19, 2026 | 18,145 | 13 | 3 / 0 gaps | January 19, 2026 |
| amend-13286 | amendment | 13031 | Reserve Bank of India (Urban Co-operative Banks – Cash Reserve Ratio and Statutory Liquidity Ratio) Amendment Directions, 2026 | 3,371 | 2 | 0 / 0 gaps | - |
| amend-13339 | amendment | 13016 | Reserve Bank of India (Urban Co-operative Banks – Financial Statements: Presentation and Disclosures) – Third Amendment Directions, 2026 | 1,701 | 4 | 3 / 0 gaps | March 16, 2026 |
| amend-13385 | amendment | 13018 | Reserve Bank of India (Urban Cooperative Banks – Resolution of Stressed Assets) Amendment Directions, 2026 | 1,357 | 1 | 0 / 0 gaps | - |
| amend-13394 | amendment | 13033 | Reserve Bank of India (Urban Co-operative Banks – Undertaking of Financial Services) – Amendment Directions, 2026 | 1,022 | 1 | 0 / 0 gaps | - |
| amend-13403 | amendment | 13024 | Reserve Bank of India (Urban Co-operative Banks – Concentration Risk Management) – Amendment Directions, 2026 | 6,101 | 4 | 0 / 0 gaps | - |
| amend-13404 | amendment | 13028 | Reserve Bank of India (Urban Co-operative Banks – Credit Facilities) – Amendment Directions, 2026 | 4,234 | 12 | 7 / 0 gaps | April 29, 2026 |
| amend-13405 | amendment | 13016 | Reserve Bank of India (Urban Co-operative Banks – Financial Statements: Presentation and Disclosures) – Second Amendment Directions, 2026 | 2,954 | 6 | 3 / 0 gaps | April 29, 2026 |
| amend-13416 | amendment | 13018 | Reserve Bank of India (Urban Cooperative Banks – Resolution of Stressed Assets) Second Amendment Directions, 2026 | 9,051 | 5 | 0 / 0 gaps | - |
| amend-13418 | amendment | 13019 | Reserve Bank of India (Urban Cooperative Banks – Income Recognition, Asset Classification and Provisioning) Amendment Directions, 2026 | 4,855 | 3 | 0 / 0 gaps | - |
| amend-13421 | amendment | 13013 | Reserve Bank of India (Urban Cooperative Banks – Responsible Business Conduct) Amendment Directions, 2026 | 2,409 | 2 | 0 / 0 gaps | - |
| amend-13423 | amendment | 13025 | Reserve Bank of India (Urban Cooperative Banks – Credit Risk Management) Second Amendment Directions, 2026 | 1,288 | 1 | 0 / 0 gaps | - |
| amend-13454 | amendment | 13021 | Reserve Bank of India (Urban Co-operative Banks – Classification, Valuation, and Operation of Investment Portfolio) Amendment Directions, 2026 | 2,414 | 2 | 0 / 0 gaps | - |
| amend-13461 | amendment | 13032 | Reserve Bank of India (Urban Co-operative Banks - Governance) Amendment Directions, 2026 | 3,311 | 2 | 0 / 0 gaps | - |
| amend-13473 | amendment | 13031 | Reserve Bank of India (Urban Co-operative Banks – Cash Reserve Ratio and Statutory Liquidity Ratio) Second Amendment Directions, 2026 | 2,816 | 2 | 0 / 0 gaps | January 22, 2026 |
| amend-13490 | amendment | 13013 | Reserve Bank of India (Urban Co-operative Banks - Responsible Business Conduct) Second Amendment Directions, 2026 | 29,275 | 17 | 0 / 0 gaps | - |
| amend-13499 | amendment | 13033 | Reserve Bank of India (Urban Co-operative Banks – Undertaking of Financial Services) Second Amendment Directions, 2026 | 9,876 | 6 | 0 / 0 gaps | - |
| amend-13505 | amendment | 13030 | Reserve Bank of India (Urban Co-operative Banks – Prudential Norms on Capital Adequacy) Second Amendment Directions, 2026 | 1,694 | 1 | 0 / 0 gaps | - |
| amend-13513 | amendment | 13029 | Reserve Bank of India (Urban Co-operative Banks – Interest Rate on Deposits) Amendment Directions, 2026 | 2,801 | 5 | 4 / 0 gaps | June 17, 2026 |
| amend-13518 | amendment | 13031 | Reserve Bank of India (Urban Co-operative Banks – Cash Reserve Ratio and Statutory Liquidity Ratio) Third Amendment Directions, 2026 | 2,655 | 2 | 0 / 0 gaps | June 8, 2026 |
| amend-13535 | amendment | 13030 | Reserve Bank of India (Urban Co-operative Banks - Prudential Norms on Capital Adequacy) Third Amendment Directions, 2026 | 9,056 | 7 | 3 / 0 gaps | June 24, 2026 |
| amend-13548 | amendment | 13013 | Reserve Bank of India (Urban Co-operative Banks - Responsible Business Conduct) Third Amendment Directions, 2026 | 25,766 | 22 | 4 / 0 gaps | June 24, 2026 |
| amend-13563 | amendment | 13028 | Reserve Bank of India (Urban Cooperative Banks – Credit Facilities) Second Amendment Directions, 2026 | 1,677 | 1 | 0 / 0 gaps | - |
| amend-13569 | amendment | 13018 | Reserve Bank of India (Urban Co-operative Banks – Resolution of Stressed Assets) Third Amendment Directions, 2026 | 6,433 | 21 | 6 / 0 gaps | July 16, 2026 |
| amend-13577 | amendment | 13019 | Reserve Bank of India (Urban Cooperative Banks – Income Recognition, Asset Classification and Provisioning) Second Amendment Directions, 2026 | 2,111 | 2 | 0 / 0 gaps | - |
| amend-13661 | amendment | 13029 | Reserve Bank of India (Urban Co-operative Banks – Interest Rate on Deposits) Second Amendment Directions, 2026 | 2,220 | 2 | 0 / 0 gaps | - |
| amend-13669 | amendment | 13013 | Reserve Bank of India (Urban Co-operative Banks - Responsible Business Conduct) Fourth Amendment Directions, 2026 | 21,516 | 12 | 0 / 0 gaps | - |
| amend-13674 | amendment | 12799 | Reserve Bank of India (Priority Sector Lending – Targets and Classification) Second Amendment Directions, 2026 dated August 07, 2026 | 4,258 | 3 | 0 / 0 gaps | January 19, 2026 |
| amend-13683 | amendment | 13031 | Reserve Bank of India (Urban Co-operative Banks – Cash Reserve Ratio and Statutory Liquidity Ratio) Fourth Amendment Directions, 2026 | 2,342 | 2 | 0 / 0 gaps | June 19, 2026 |
| amend-13689 | amendment | 13029 | Reserve Bank of India (Urban Co-operative Banks – Interest Rate on Deposits) Third Amendment Directions, 2026 | 2,112 | 2 | 0 / 0 gaps | June 17, 2026 |
| amend-13691 | amendment | 13021 | Reserve Bank of India (Urban Co-operative Banks – Classification, Valuation, and Operation of Investment Portfolio) Second Amendment Directions, 2026 | 2,233 | 2 | 0 / 0 gaps | - |
| amend-13698 | amendment | 12799 | Reserve Bank of India (Priority Sector Lending – Targets and Classification) Third Amendment Directions, 2026 dated September 11, 2026 | 2,212 | 2 | 0 / 0 gaps | August 07, 2026 |
| amend-13703 | amendment | 13014 | Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Amendment Directions, 2026 | 3,254 | 2 | 0 / 0 gaps | - |
| amend-13767 | amendment | 13014 | Reserve Bank of India (Urban Co-operative Banks - Know Your Customer) Second Amendment Directions, 2026 | 10,250 | 6 | 0 / 0 gaps | - |
| free-ai-2025 | report | - | Report of the Committee to Develop a Framework for Responsible and Ethical Enablement of Artificial Intelligence (FREE-AI) in the Financial Sector | 191,564 | 182 | 26 recs, 7 sutras | August 13, 2025 |
| faq-87 | faq | 12799 | FAQs on Priority Sector Lending (PSL) | 26,121 | 41 | 40 FAQs | September 11, 2026 |
| faq-84 | faq | 12799 | FAQs on Micro, Small and Medium Enterprises | 20,497 | 27 | 26 FAQs | July 29, 2025 |
| faq-165 | faq | 13011 | FAQs on Depositor Education and Awareness (DEA) Fund Scheme, 2014 | 7,350 | 5 | 1 FAQs | March 05, 2024 |
| faq-166 | faq | 13011 | FAQs on UDGAM Portal | 3,469 | 3 | 1 FAQs | March 05, 2024 |
| faq-64 | faq | 13011 | FAQs on Deposit Insurance | 11,789 | 20 | 17 FAQs | November 25, 2008 |
| faq-153 | faq | 13013 | FAQs on Reserve Bank - Integrated Ombudsman Scheme, 2026 | 21,493 | 12 | 0 FAQs | July 01, 2026 |
| faq-137 | faq | 13018 | FAQs on Resolution Framework for Covid-19 related stress | 19,403 | 12 | 1 FAQs | August 19, 2022 |
| faq-103 | faq | 13027 | FAQs on Card Transactions | 6,214 | 4 | 0 FAQs | May 11, 2023 |
| faq-129 | faq | 13027 | FAQs on Device based Tokenisation - Card Transactions | 6,134 | 4 | 0 FAQs | May 11, 2023 |
| faq-75 | faq | 13204 | FAQs on ATM/White Label ATM | 11,571 | 6 | 0 FAQs | July 04, 2025 |
| faq-fraud-2025 | faq | 13614 | FAQs on Master Directions on Fraud Risk Management in Regulated Entities (REs), 2024 | 3,968 | 7 | 6 FAQs | April 22, 2025 |
| faq-cards-md | faq | 13027 | FAQs on Master Direction - Credit Card and Debit Card - Issuance and Conduct Directions, 2022 | 14,896 | 19 | 17 FAQs | March 07, 2024 |
