# KYC Master Directions: inspection rules

Rulebook for the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025 (RBI/DOR/2025-26/291), as updated on November 27, 2026. Risk area: operational risk.

Status: draft v1.0 for review by the inspecting officer. Approved approach from the sample of 14 Dec 2026: outcomes are Complied or Not complied only; every Not complied becomes a finding that the inspector validates before it becomes an observation; observation wording is provisional until the report format is shared.

Read [rulebook.md](rulebook.md) for the full rules. Call for the items in [indent.csv](indent.csv): one row per field, database tables first (29 tables), then the documents that are not kept in a database (9 kinds). See [coverage.csv](coverage.csv) for the rule step that tests each of the 660 units of the Direction (every sub-item, proviso and explanation); the tags are kept in [trace.yaml](trace.yaml). Edit the YAML files, then run `python3 inspection-rules/tools/build.py` to check and rebuild.

## Combined rules

| ID | Rule | Paragraphs |
| --- | --- | --- |
| R-KYC-01 | Board-approved KYC policy with its four key elements | 5(1), 5(2), 10, 15 |
| R-KYC-02 | KYC policy contains every provision the Direction requires | 5(3), 7, 8, 16, 17, 18, 19(2), 19(4), 20(7), 41(1), 41(3)(iii), 41(5)(iv), 41(5)(v), 42, 67(2) |
| R-KYC-03 | ML / TF risk assessment carried out, documented, reviewed annually and placed before the Board | 9(1), 9(2), 9(3), 10 |
| R-KYC-04 | ML / TF risk assessed before launching new products, practices or technologies | 71 |
| R-KYC-05 | KYC compliance framework, audit coverage and no outsourcing of KYC decisions | 11, 12 |
| R-KYC-06 | Designated Director and Principal Officer appointed and communicated | 13, 14, 4(1)(vii), 4(1)(xvii) |
| R-KYC-07 | Robust, Board-approved process for changing the registered mobile number of non-face-to-face accounts | 5(3)(v)(a), 24(2), 43(2) |
| R-KYC-08 | Staff screening at hiring and ongoing KYC / AML training | 78 |
| R-KYC-09 | No account in an anonymous, fictitious or benami name | 16(1) |
| R-KYC-10 | CDD completed and mandatory documents obtained before an account is opened or operated (individuals) | 16(2), 16(3), 16(4), 20(1), 22, 75, 4(2)(v) |
| R-KYC-11 | One customer, one UCIC, and UCIC for frequent walk-in customers | 16(6), 69, 70 |
| R-KYC-12 | CDD of every joint holder and every person acting on behalf of a customer | 16(7), 16(8) |
| R-KYC-13 | PAN verified from the issuing authority's database | 16(10), 41(5)(ii), 43(4), 26(2)(xi), 75 |
| R-KYC-14 | Digital signature verified on equivalent e-documents | 16(11), 22 |
| R-KYC-15 | GST number verified where available | 16(12) |
| R-KYC-16 | No denial of banking to disadvantaged persons; reasons recorded for every rejection | 17 |
| R-KYC-17 | STR considered where CDD could not be completed, and no tipping-off | 16(2), 18 |
| R-KYC-18 | Every customer placed in a risk category using the prescribed parameters | 19(1), 19(2), 19(3), 43(6) |
| R-KYC-19 | Risk categorisation reviewed at least once in six months, with monitoring matched to risk | 40, 40(1) |
| R-KYC-20 | Risk category kept confidential from the customer | 19(4) |
| R-KYC-21 | Customers identified for walk-in, non-account and structured transactions of ₹50,000 and above | 20(2), 20(3), 20(4), 20(5), 20(6), 73(2)(i)(b), 76(1) |
| R-KYC-22 | Reliance on CDD by a third party or intermediary only within the conditions | 21, 45(5), 45(6) |
| R-KYC-23 | Aadhaar used lawfully (authentication, offline verification, redaction and the exception database) | 22, 26(2)(vii) |
| R-KYC-24 | Digital KYC done only through the bank's controlled application, with the prescribed safeguards | 23 |
| R-KYC-25 | Aadhaar OTP e-KYC (non-face-to-face) accounts kept within limits and converted within one year | 24 |
| R-KYC-26 | V-CIP infrastructure meets the minimum standards | 25, 26(1) |
| R-KYC-27 | V-CIP sessions follow the procedure, and records are kept in India | 26(2), 26(3) |
| R-KYC-28 | Small accounts operated within limits and conditions | 27, 4(1)(xix) |
| R-KYC-29 | Account transferred between branches only with KYC complete and not due | 28 |
| R-KYC-30 | Sole proprietary firm accounts have the proprietor's CDD and two activity proofs | 29, 30, 31 |
| R-KYC-31 | Legal entity accounts have the prescribed certified documents | 32, 33, 34, 35, 36 |
| R-KYC-32 | Beneficial owners of legal persons identified and verified | 37, 4(1)(iv), 45(4) |
| R-KYC-33 | Ongoing due diligence through a transaction monitoring system that covers the mandated patterns | 38, 39, 54 |
| R-KYC-34 | Accounts of marketing and multi-level marketing firms closely monitored and red flags reported | 40(2) |
| R-KYC-35 | Periodic updation of KYC within the mandated periodicity | 41(1), 41(2) |
| R-KYC-36 | Updation of individual customers done by the prescribed method and recorded | 41(3), 41(5)(i), 41(5)(iii), 64(9) |
| R-KYC-37 | Updation of non-individual customers, with beneficial ownership refreshed | 41(4) |
| R-KYC-38 | Advance intimations and reminders sent for periodic updation, and customers told to report changes | 41(6), 41(7) |
| R-KYC-39 | PAN or Form 60 obtained from existing customers, with notice before ceasing operations | 42 |
| R-KYC-40 | Enhanced due diligence for non-face-to-face onboarding | 43 |
| R-KYC-41 | Politically exposed persons identified, approved by senior management and monitored | 44 |
| R-KYC-42 | Client accounts opened by professional intermediaries | 45(1), 45(2), 45(3), 45(4) |
| R-KYC-43 | Self Help Group accounts opened with CDD of all office bearers | 46 |
| R-KYC-44 | Foreign student NRO accounts opened and operated within conditions | 47 |
| R-KYC-45 | Foreign Portfolio Investor accounts opened on the prescribed documents | 48 |
| R-KYC-46 | Transaction and identification records kept for five years and retrievable quickly | 49(1), 49(2), 49(3), 49(4), 49(5), 49(6), 49(7), 73(2)(ii)(b), 73(3)(iii), 76(2) |
| R-KYC-47 | Non-profit organisation customers registered on NITI Aayog DARPAN | 50, 4(1)(xiii) |
| R-KYC-48 | Reports to FIU-IND filed fully and on time, kept confidential, and no account restricted only because of an STR | 51, 52, 53 |
| R-KYC-49 | Customers and transactions screened against sanctions and designated lists, with lists checked daily | 16(9), 55(1), 55(2), 56(2), 56(3), 56(6), 57, 58, 73(3)(ii) |
| R-KYC-50 | Matches reported and freeze / unfreeze orders under UAPA and WMD Act carried out without delay | 55(3), 55(4), 56(1), 56(4), 56(5), 56(7), 56(8), 56(9) |
| R-KYC-51 | Enhanced due diligence for persons from FATF-listed jurisdictions, and countermeasures applied | 59, 60 |
| R-KYC-52 | Customer information kept secret and not used for cross-selling without consent | 62 |
| R-KYC-53 | Foreign contributions received only as the FCRA permits | 63 |
| R-KYC-54 | KYC records uploaded to CKYCR on time and the KYC Identifier used and shared | 64(2), 64(4), 64(5), 64(6), 64(7), 64(8), 64(10) |
| R-KYC-55 | FATCA / CRS registration, reporting and monitoring | 65 |
| R-KYC-56 | No payment of cheques or drafts presented after three months | 66 |
| R-KYC-57 | Highly suspicious transactions and accounts identified by objective parameters, with debit holds properly approved | 67(1), 67(2), 4(2)(via), 4(2)(viia), 4(2)(viib), 4(2)(ixa) |
| R-KYC-58 | Debit hold procedure followed within the prescribed timelines, with records kept | 67(3), 67(4), 67(5), 67(6), 67(7), 67(8), 49(1A), 4(2)(viiia), 4(2)(ixb) |
| R-KYC-59 | Grievance redressal for debit hold actions | 67(9) |
| R-KYC-60 | Account payee cheques collected only for the payee | 68 |
| R-KYC-61 | Correspondent banking relationships approved and checked as required | 72, 5(3)(v)(b) |
| R-KYC-62 | Wire transfers carry complete originator and beneficiary information | 73(1), 73(2)(i)(a), 73(2)(i)(c), 73(2)(ii)(a), 73(2)(ii)(c), 73(2)(ii)(d), 73(2)(iii), 73(2)(iv), 73(3)(i) |
| R-KYC-63 | Remittances and products of ₹50,000 and above only by debit to account or cheque, with PAN, and purchaser named on drafts | 74, 76(4), 76(5) |
| R-KYC-64 | Third-party product sales monitored by AML software | 76(3) |
| R-KYC-65 | 'At par' cheque facility used only as permitted and monitored | 77 |

## Scenario-based rules

| ID | Scenario | Combines |
| --- | --- | --- |
| S-KYC-01 | Overdue KYC by risk category, with the notice trail before and after the due date | R-KYC-35, R-KYC-38, R-KYC-36 |
| S-KYC-02 | High-risk customers without the higher care the Direction expects | R-KYC-18, R-KYC-19, R-KYC-35, R-KYC-33 |
| S-KYC-03 | Money mule indicators in accounts the bank did not flag | R-KYC-33, R-KYC-57, R-KYC-48, R-KYC-18 |
| S-KYC-04 | Mobile numbers and contact details shared by unrelated customers or with staff | R-KYC-24, R-KYC-09, R-KYC-07, R-KYC-40 |
| S-KYC-05 | Non-face-to-face accounts that skipped one or more EDD safeguards | R-KYC-40, R-KYC-13, R-KYC-18, R-KYC-07 |
| S-KYC-06 | OTP e-KYC accounts that crossed limits or the one-year window | R-KYC-25, R-KYC-54 |
| S-KYC-07 | Small accounts that outgrew their limits and stayed open | R-KYC-28, R-KYC-33 |
| S-KYC-08 | PEPs without approval, high-risk tag or enhanced monitoring | R-KYC-41, R-KYC-18, R-KYC-33 |
| S-KYC-09 | Debit hold cases traced from placement to release, against every timeline | R-KYC-57, R-KYC-58, R-KYC-59 |
| S-KYC-10 | Sanctions list change followed through to screening, reporting and freezing | R-KYC-49, R-KYC-50 |
| S-KYC-11 | CKYCR lifecycle from account opening to periodic updation | R-KYC-54, R-KYC-35, R-KYC-36 |
| S-KYC-12 | Cash transactions split to stay below ₹50,000 | R-KYC-21, R-KYC-63, R-KYC-11 |
| S-KYC-13 | Cash transactions above the CTR threshold missing from the Cash Transaction Reports | R-KYC-48, R-KYC-33 |
| S-KYC-14 | Third-party cheques deposited and cashed out quickly | R-KYC-33, R-KYC-60 |
| S-KYC-15 | AML alerts that went nowhere | R-KYC-33, R-KYC-48, R-KYC-17 |
| S-KYC-16 | Accounts opened as minors not refreshed on majority | R-KYC-36, R-KYC-35 |
| S-KYC-17 | Legal entities with missing beneficial owners and stale KYC | R-KYC-32, R-KYC-31, R-KYC-37, R-KYC-35 |
| S-KYC-18 | Non-profit organisations receiving foreign or high-value funds without DARPAN, FCRA or EDD | R-KYC-47, R-KYC-53, R-KYC-18, R-KYC-51 |
| S-KYC-19 | Wire transfers by walk-in customers without identification or complete information | R-KYC-62, R-KYC-21, R-KYC-49 |

## Open points for the inspecting officer

- Inspection defaults used where the Direction sets no number (for example the frequent walk-in count in R-KYC-11, and the mule indicator cut-offs in S-KYC-03) can be changed per inspection.
- CTR and STR timelines in R-KYC-48 and S-KYC-13 follow Rules 3 and 8 of the PML (Maintenance of Records) Rules, 2005; confirm against current FIU-IND guidance before use.
- Coverage is checked automatically down to every sub-item: 447 of the 660 units are tested by a named rule step, 60 are lead-in text tested through their sub-items, and 153 carry no testable requirement (110 of them definitions in paragraph 4), each with its reason in coverage.csv.
