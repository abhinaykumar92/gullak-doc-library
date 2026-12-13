# Inspection rulebook: Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025

Risk area: **operational-risk** · Rulebook **KYC** version 1.0-draft · prepared 2026-12-14 · draft for review by the inspecting officer

Source: Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025, RBI/DOR/2025-26/291, DOR.AML.REC.No.210/14.01.006/2025-26, dated November 28, 2025, updated as on November 27, 2026. Amendments: Amendment Directions, 2025 dated December 29, 2025 (Explanation under paragraph 64(10)); Amendment Directions, 2026 dated September 18, 2026 (paragraph 4(1)(v)); Second Amendment Directions, 2026 dated November 27, 2026 (paragraphs 4(2)(via), 49(1A), 67).

65 rules (R-KYC-nn) and 19 scenario-based rules (S-KYC-nn). Every paragraph of the Direction is cited by at least one of them, or listed at the end as carrying no testable requirement.

## How a rule becomes an observation

1. Rule run: the test is run on the evidence. Outcome C, NC, NA or NV.
2. Finding: every NC creates a finding with the rule ID, the counts, and the list of cases (annex).
3. Validation (human in the loop): the inspector checks a sample of the cases against source records and marks the finding Confirmed or Dropped, with a reason.
4. Observation: a Confirmed finding is written up with the rule's observation template, counts filled in.

Outcomes: **C** Complied; **NC** Not complied; **NA** Not applicable (the bank does not have the activity, for example no V-CIP or no correspondent banking); **NV** Not verified (evidence not furnished or incomplete; never treated as Complied, and listed in the report).

Conventions:

- **Reference date:** Inspection reference date (the 'as on' date of the inspection).
- **Inspection period:** From the day after the previous inspection reference date to the current reference date.
- **Data flags:** Data tests find prima facie cases. A case is counted in an observation only after validation.
- **Paras:** Paragraph references follow the Direction, e.g. 41(1), 26(2)(xv), 4(2)(viia).

## Rules

### Chapter II – General

#### R-KYC-01 Board-approved KYC policy with its four key elements

- **Paragraphs:** 5(1), 5(2), 10, 15
- **Rule:** The bank must have a KYC policy approved by the Board of Directors or by a committee to which the Board has delegated this power. The policy must contain all four key elements: Customer Acceptance Policy, Risk Management, Customer Identification Procedures and Monitoring of Transactions. The bank must also have Board-approved policies, controls and procedures for its risk-based approach to ML / TF risk.
- **Applies to:** All banks
- **Test type:** policy
- **Period:** Policy in force on the reference date, and every version in force during the inspection period
- **Evidence and fields:**
    - POL-KYC (POL): policy_text, approval_authority, approval_date, board_resolution_ref, delegation_resolution_ref
    - MIN-BOARD (MIN): meeting_date, body, agenda_item, decision
- **Test:**
    1. Obtain the policy in force and the Board or committee resolution approving it.
    2. If a committee approved it, check that a Board resolution delegated this power to that committee.
    3. Check that the policy has a section for each of the four elements in paragraph 5(2).
    4. Check that Board-approved risk-based approach controls and procedures exist (in the policy or separately).
    5. Evidence that the bank monitors how the controls work and strengthened them where gaps were found (compliance or audit reports, Board notes) (10).
- **Not complied if:** No KYC policy, or the approver is neither the Board nor a committee with delegated power. Any of the four key elements is missing. No Board-approved risk-based approach controls and procedures. Step 5 shows no monitoring of the controls (sub-item check).
- **Observation (no policy):** The bank had not put in place a KYC policy approved by its Board of Directors or a committee of the Board to which the power had been delegated, in contravention of paragraph 5(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (elements missing):** The KYC policy of the bank, approved by {approval_authority} on {approval_date}, did not include {missing_elements} as key element(s), in contravention of paragraph(s) 5(2) {and_15} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (no rba):** The bank had not put in place Board-approved policies, controls and procedures for a risk-based approach to mitigation and management of ML / TF risks, in contravention of paragraph 10 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-02 KYC policy contains every provision the Direction requires

- **Paragraphs:** 5(3), 7, 8, 16, 17, 18, 19(2), 19(4), 20(7), 41(1), 41(3)(iii), 41(5)(iv), 41(5)(v), 42, 67(2)
- **Rule:** The Board-approved KYC policy must contain each provision listed in the checklist below. Each missing provision is a separate gap and is reported with its own paragraph.
- **Applies to:** All banks (item 2 only if the bank is part of a group)
- **Test type:** policy
- **Period:** Policy in force on the reference date
- **Evidence and fields:**
    - POL-KYC (POL): policy_text
    - INFO-FORMS (INFO): format_name, sample_copy
- **Test:**
    Mark each item Present or Absent in the policy text:
    1. 5(3)(i) to (iv): periodic updation; exceptional measures for updation; OVD / deemed OVD for change of address; updation at any branch.
    2. 7: group-wide AML / CFT programme with information-sharing safeguards (only if the bank is part of a group).
    3. 8: compliance with the PML Act and Rules, and protection against ML, TF and proliferation financing.
    4. 16(1) to (12): each of the twelve Customer Acceptance Policy items (no anonymous / benami accounts; no account where CDD cannot be applied, with STR consideration; no relationship without CDD; mandatory information at opening and periodic updation; extra information only with consent; CDD at UCIC level; CDD of all joint holders; when a person may act for another; sanctions list matching; PAN, digital signature and GST verification).
    5. 17: no denial to financially or socially disadvantaged persons and PwDs; reasons for rejection recorded.
    6. 18: no CDD where it would tip off the customer; file an STR instead.
    7. 19(2) and 19(4) proviso: principles of risk categorisation; the non-intrusive information collected from each risk category.
    8. 20(7): no introductions sought for opening accounts. Also check the account opening form has no introducer column.
    9. 41(1): periodicity of updation (2 / 8 / 10 years or shorter).
    10. 41(3)(iii): whether a copy of OVD / deemed OVD is required for address at updation (only if the bank requires it).
    11. 41(5)(iv) and (v): updation at any branch, if offered; additional or exceptional measures adopted.
    12. 42 proviso: relaxation for customers unable to give PAN / Form 60 due to injury, illness or infirmity, with enhanced monitoring.
    13. 67(2): debit hold only on a high degree of suspicion, approved at a higher level, no mechanical account-level holds.
- **Not complied if:** Any applicable item is absent. Each absent item is listed with its paragraph.
- **Observation:** The KYC policy of the bank did not provide for {missing_items}, as required under paragraph(s) {missing_paras} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-03 ML / TF risk assessment carried out, documented, reviewed annually and placed before the Board

- **Paragraphs:** 9(1), 9(2), 9(3), 10
- **Rule:** The bank must carry out and document an ML / TF risk assessment covering clients, geographies, products, services, transactions and delivery channels. The Board (or its delegated committee) must fix its periodicity, it must be reviewed at least once a year, and its outcome must be placed before the Board or the delegated committee. The bank must monitor its controls and strengthen them where needed.
- **Applies to:** All banks
- **Test type:** policy, process
- **Period:** Last 2 years (to see two annual cycles)
- **Comparison:** Current assessment against the previous one, to see whether ratings and controls were updated
- **Evidence and fields:**
    - INFO-RA (INFO): assessment_title, scope, date, approved_by, risk_ratings, mitigation_measures
    - MIN-BOARD (MIN): meeting_date, body, agenda_item, decision
    - COM-AUTH (COM): authority, subject, sent_date
- **Test:**
    1. Obtain the last two risk assessments and the minutes where they were placed.
    2. Check the scope covers all six dimensions in 9(1) and refers to sector vulnerabilities shared by the regulator.
    3. Check the Board / committee fixed the periodicity and the gap between assessments is 12 months or less.
    4. Check the outcome was placed before the Board or the delegated committee.
    5. Check the outcome was made available to competent authorities and self-regulating bodies when they asked for it (9(3)).
- **Not complied if:** No documented assessment, or a dimension in 9(1) is not covered. More than 12 months between two assessments, or none in the last 12 months. Outcome not placed before the Board or delegated committee. Step 5 fails or finds 1 or more cases (sub-item check).
- **Observation (not done):** The bank had not carried out a Money Laundering (ML) and Terrorist Financing (TF) Risk Assessment exercise during {period}, in contravention of paragraph 9(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (not reviewed):** The bank had not reviewed its ML / TF Risk Assessment at least annually; the last review was carried out on {last_date}, in contravention of paragraph 9(2) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (scope gap):** The ML / TF Risk Assessment of the bank did not cover {missing_dimensions}, in contravention of paragraph 9(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (not placed):** The outcome of the ML / TF Risk Assessment exercise carried out on {date} was not placed before the Board of Directors or its delegated committee, in contravention of paragraph 9(3) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-04 ML / TF risk assessed before launching new products, practices or technologies

- **Paragraphs:** 71
- **Rule:** Before launching or using a new product, business practice, delivery mechanism or technology, the bank must assess its ML / TF risk and put in place risk-based mitigation such as EDD and transaction monitoring.
- **Applies to:** Banks that launched new products, channels or technologies in the inspection period
- **Test type:** process
- **Period:** Inspection period
- **Evidence and fields:**
    - INFO-RA (INFO): assessment_title, scope, date, approved_by, mitigation_measures
    - MIN-BOARD (MIN): meeting_date, agenda_item, decision
    - INFO-SYSTEM (INFO): system_name, module, demo_date, parameter, value
- **Test:**
    1. List products, channels and technologies launched in the period (for example UPI, mobile banking, V-CIP, BC model).
    2. For each, find an ML / TF risk assessment dated before the launch date.
    3. For each new product or channel, check the EDD measures and monitoring scenarios that the assessment called for were put in place (71(2)).
- **Not complied if:** Any launch without a prior ML / TF risk assessment. Step 3 fails or finds 1 or more cases (sub-item check).
- **Observation:** The bank launched {n} new product(s) / delivery channel(s) ({names}) without undertaking an ML / TF risk assessment prior to their launch, in contravention of paragraph 71 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-05 KYC compliance framework, audit coverage and no outsourcing of KYC decisions

- **Paragraphs:** 11, 12
- **Rule:** The bank must name its Senior Management for KYC compliance, allocate responsibility for implementation, have an independent evaluation of its compliance function, cover KYC / AML in concurrent or internal audit, and put quarterly audit notes and compliance before the Audit Committee. The decision on whether KYC norms are complied with must not be outsourced.
- **Applies to:** All banks
- **Test type:** policy, process
- **Period:** Last 4 quarters
- **Evidence and fields:**
    - POL-KYC (POL): policy_text
    - AUD (AUD): report_type, period_covered, auditor, date, kyc_findings, compliance_status
    - MIN-BOARD (MIN): meeting_date, body, agenda_item
    - AGR (AGR): counterparty, agreement_type, obligation_clauses
- **Test:**
    1. Policy names Senior Management for KYC and allocates responsibility (11(1), 11(2)).
    2. An independent evaluation of the compliance function exists for the period (11(3)).
    3. Concurrent / internal audit scope covers KYC / AML (11(4)).
    4. Audit Committee minutes show audit notes and compliance on KYC in each of the last 4 quarters (11(5)).
    5. No agreement or practice leaves the KYC compliance decision to a vendor, BC or other third party (12).
- **Not complied if:** Any of steps 1 to 5 fails. A quarter with no Audit Committee placement counts as one gap.
- **Observation (senior mgmt or responsibility):** The bank had not specified the Senior Management for the purpose of KYC compliance and / or allocated responsibility for effective implementation of its KYC policies and procedures, in contravention of paragraph(s) 11(1) and 11(2) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (no independent evaluation):** The bank had not carried out an independent evaluation of its compliance functions with regard to KYC policies and procedures, in contravention of paragraph 11(3) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (audit scope):** The concurrent / internal audit system of the bank did not verify compliance with KYC / AML policies and procedures, in contravention of paragraph 11(4) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (audit committee):** Quarterly audit notes and compliance on KYC / AML were not submitted to the Audit Committee for {n} of the last four quarters ({quarters}), in contravention of paragraph 11(5) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (outsourced):** The bank had outsourced the decision-making function of determining compliance with KYC norms to {party}, in contravention of paragraph 12 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-06 Designated Director and Principal Officer appointed and communicated

- **Paragraphs:** 13, 14, 4(1)(vii), 4(1)(xvii)
- **Rule:** The Board must nominate a Designated Director (senior management or equivalent) and the bank must have a Principal Officer at management level. The two must be different persons. The name, designation, address and contact details of both must be communicated to FIU-IND and RBI, including after every change.
- **Applies to:** All banks
- **Test type:** process
- **Period:** Inspection period (every change)
- **Evidence and fields:**
    - MIN-BOARD (MIN): meeting_date, body, decision
    - COM-AUTH (COM): authority, subject, sent_date, reference_no, acknowledgement
    - POL-KYC (POL): policy_text
- **Test:**
    1. Board resolution nominating the Designated Director; check the person is senior management or equivalent.
    2. Appointment of the Principal Officer at management level.
    3. Designated Director and Principal Officer are not the same person.
    4. Communication to both FIU-IND and RBI for the current holders and for each change in the period.
    5. The Principal Officer's responsibilities (compliance, transaction monitoring, sharing and reporting information) are written in the policy or the appointment order (14(1)).
- **Not complied if:** Either post vacant, the same person holds both, or details not communicated to FIU-IND or RBI. Step 5 fails or finds 1 or more cases (sub-item check).
- **Observation (not appointed):** The bank had not nominated a {post} as on {date}, in contravention of paragraph {para} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (same person):** The bank had nominated its Principal Officer, {name}, as the Designated Director, in contravention of paragraph 13(3) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (not communicated):** The bank had not communicated the name, designation, address and contact details of its {post} to {authority}, in contravention of paragraph {para} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-07 Robust, Board-approved process for changing the registered mobile number of non-face-to-face accounts

- **Paragraphs:** 5(3)(v)(a), 24(2), 43(2)
- **Rule:** The bank must have a Board-approved policy with a robust due diligence process for requests to change the registered mobile number in accounts opened non-face-to-face. Each change must follow that process. In non-face-to-face accounts no alternate mobile number may be linked after CDD for OTPs and alerts, and in Aadhaar OTP e-KYC accounts alerts and OTPs go only to the Aadhaar-registered mobile.
- **Applies to:** Banks with accounts opened in non-face-to-face mode
- **Test type:** policy, data
- **Period:** Inspection period
- **Evidence and fields:**
    - POL-OTHER (POL): policy_name, policy_text, approval_authority, approval_date
    - REG-MOBCHG (REG): cust_id, account_no, onboarding_mode, old_mobile, new_mobile, request_date, request_channel, verification_steps, approved_by, effective_date
    - DUMP-ACCT (DUMP): account_no, cust_id, onboarding_mode, open_date
- **Test:**
    1. Board-approved mobile number change policy exists.
    2. Population: mobile number changes in accounts with onboarding_mode non-face-to-face (OTP e-KYC, CKYCR, DigiLocker, e-document).
    3. Exception: a change without the verification steps the policy requires, or approved below the level it requires.
    4. Exception: a second (alternate) mobile number linked for OTP or alerts in such an account.
- **Not complied if:** No Board-approved policy, or 1 or more exceptions.
- **Observation:** The bank changed the registered mobile number in {n} accounts opened in non-face-to-face mode without following the due diligence process laid down in its Board-approved policy, in contravention of paragraphs 5(3)(v)(a) and 43(2) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-08 Staff screening at hiring and ongoing KYC / AML training

- **Paragraphs:** 78
- **Rule:** The bank must screen staff at recruitment under a Know Your Employee policy and run an ongoing KYC / AML / CFT training programme, with separate focus for frontline, compliance and new-customer staff. The audit function must be staffed with persons trained in KYC / AML.
- **Applies to:** All banks
- **Test type:** policy, data
- **Period:** Inspection period
- **Evidence and fields:**
    - POL-OTHER (POL): policy_name, policy_text, approval_date
    - REG-HR (REG): employee_id, role, joining_date, screening_done, training_course, training_date
- **Test:**
    1. Know Your Employee policy exists and is part of hiring.
    2. Staff recruited in the period without screening.
    3. Frontline, compliance and account-opening staff with no KYC / AML training in the period.
    4. Audit staff with no KYC / AML training.
    5. Staff posted to KYC / AML / CFT work (Principal Officer's cell, alert review team) were selected on recorded criteria such as integrity and KYC / AML knowledge; training differs for frontline, compliance and new-customer staff, and front desk staff are trained on customer-education issues (78(2), 78(3)).
- **Not complied if:** No Know Your Employee policy or no training programme. Any staff in step 2, 3 or 4. Step 5 fails or finds 1 or more cases (sub-item check).
- **Observation (no kye):** The bank had not put in place a screening mechanism, including a Know Your Employee / Staff policy, as a part of its recruitment process, in contravention of paragraph 78(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (not screened):** {n} of the {N} staff recruited during {period} were not screened as per the bank's Know Your Employee policy, in contravention of paragraph 78(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (not trained):** {n} staff deployed in frontline / compliance / account opening / audit functions had not been imparted any training on KYC / AML / CFT during {period}, in contravention of paragraph 78(3) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

### Chapter III – Customer Acceptance Policy

#### R-KYC-09 No account in an anonymous, fictitious or benami name

- **Paragraphs:** 16(1)
- **Rule:** No account may be held in an anonymous, fictitious or benami name. Every account holder must be a real, identified person whose identity records are consistent with each other and unique to that person.
- **Applies to:** All banks
- **Test type:** data
- **Period:** Accounts open on the reference date or opened during the inspection period
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_name, date_of_birth, pan, ovd_type, ovd_number_masked, aadhaar_reference, mobile_no, address_current
    - DUMP-ACCT (DUMP): account_no, cust_id, holder_role, open_date, status
- **Test:**
    Flag a customer when any of these holds:
    1. Name blank, one character, numeric only, or a placeholder (TEST, DUMMY, XXX, CASH, SUNDRY, UNKNOWN, NA, SELF).
    2. The same PAN, OVD number or Aadhaar reference sits under two or more customers with different names.
    3. Name and date of birth match another customer but the identity numbers differ.
    4. No identity document at all (ovd_type, pan / form60 and aadhaar_reference all blank).
    Verify a sample of flagged cases against the account opening form before counting.
- **Not complied if:** 1 or more confirmed cases.
- **Observation:** The bank was maintaining {n} account(s) in anonymous / fictitious / benami names (details in Annex {annex}), in contravention of paragraph 16(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-10 CDD completed and mandatory documents obtained before an account is opened or operated (individuals)

- **Paragraphs:** 16(2), 16(3), 16(4), 20(1), 22, 75, 4(2)(v), 4(1)(xiv), 16(5)
- **Rule:** The bank must complete CDD before it opens an account or allows any transaction. For an individual (and for a beneficial owner, authorised signatory or power of attorney holder of an entity) it must hold: Aadhaar number, proof of possession of Aadhaar, an OVD or equivalent e-document, or a KYC Identifier with consent; and PAN, its equivalent e-document, or Form 60; and the mandatory information its own policy specifies.
- **Applies to:** All banks; small accounts (R-KYC-28) and OTP e-KYC accounts (R-KYC-25) have their own conditions
- **Test type:** data
- **Period:** Accounts opened during the inspection period; transactions during the inspection period
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_type, ovd_type, ovd_number_masked, aadhaar_reference, ckyc_identifier, pan, form60_flag, kyc_status, onboarding_date, occupation_or_business, annual_income, address_current, ckyc_consent_flag, ckyc_download_ref, deemed_ovd_flag, ovd_current_address_date, nationality
    - DUMP-ACCT (DUMP): account_no, cust_id, holder_role, open_date, account_type, status
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr
    - POL-KYC (POL): policy_text
    - INFO-FILES (INFO): cust_id, file_type, file_contents
    - INFO-FORMS (INFO): format_name, sample_copy
- **Test:**
    1. Population: individual customers (and individual signatories / POA holders) of accounts opened in the period, excluding small and OTP e-KYC accounts.
    2. Exception A (identity): no Aadhaar number, proof of possession of Aadhaar, OVD / e-document or KYC Identifier on record.
    3. Exception B (PAN): neither PAN, e-PAN nor Form 60 on record.
    4. Exception C (policy fields): any field the bank's own policy lists as mandatory is blank (16(4)).
    5. Exception D (operations): a transaction posted while kyc_status was incomplete.
    6. Exception E (KYC Identifier): customer onboarded on a KYC Identifier with no record of the explicit consent to download, or no CKYCR download reference (22(4), 22(6) first proviso (v)).
    7. Exception F (deemed OVD): address proved by a deemed OVD (utility bill, property or municipal tax receipt, pension payment order, employer's allotment letter) and no OVD with the current address within three months; utility bill more than two months old on the opening date; on a sample of files, a foreign national's address document not issued by a foreign government department or without the embassy letter, or an OVD in a changed name without a marriage certificate or gazette notification (4(1)(xiv) proviso and Explanation).
    8. Account opening form asks for information beyond the policy's mandatory list with no consent line for it (16(5); form review).
- **Not complied if:** 1 or more exceptions in A to D. Any of steps 6 to 8 fails or finds 1 or more cases (sub-item checks).
- **Observation:** The bank had opened {n} account(s) during {period} without obtaining {missing_items} as part of the customer due diligence procedure, and allowed transactions in {m} of them, in contravention of paragraphs 16(3), 22 {and_75} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-11 One customer, one UCIC, and UCIC for frequent walk-in customers

- **Paragraphs:** 16(6), 69, 70
- **Rule:** Every individual customer, new and existing, must have one Unique Customer Identification Code, and CDD is applied at that level. Walk-in or occasional customers who transact frequently must be identified and allotted a UCIC.
- **Applies to:** All banks
- **Test type:** data
- **Period:** Reference date (customer master); inspection period (walk-in transactions)
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_name, cust_type, date_of_birth, pan, ovd_number_masked, aadhaar_reference, mobile_no
    - DUMP-REMIT (DUMP): purchaser_name, purchaser_pan, id_document_ref, issue_date, amount, walk_in_flag
- **Test:**
    1. Individual customers with no cust_id on any account.
    2. Duplicate UCICs: group individual customers by PAN, then Aadhaar reference / OVD number, then name with date of birth; any group with more than one cust_id.
    3. Frequent walk-ins: group walk-in transactions by PAN or ID reference; a person with more transactions in the period than the bank's own threshold (where the bank has none, use the inspection default of 5, which the inspector can change) and no UCIC.
- **Not complied if:** Any case in step 1, 2 or 3.
- **Observation:** The bank had allotted multiple customer IDs (UCICs) to {n} individual customers (covering {m} customer IDs) {and_walk_in}, in contravention of paragraphs 16(6) and 69 {and_70} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-12 CDD of every joint holder and every person acting on behalf of a customer

- **Paragraphs:** 16(7), 16(8)
- **Rule:** CDD must be completed for every holder of a joint account and for every person who operates an account on behalf of another (mandate holder, power of attorney holder, authorised signatory). The bank's policy must say when a person may act for another, and actual cases must fall within it.
- **Applies to:** All banks
- **Test type:** data
- **Period:** Accounts open on the reference date
- **Evidence and fields:**
    - DUMP-ACCT (DUMP): account_no, cust_id, holder_role, open_date, status
    - DUMP-CUST (DUMP): cust_id, kyc_status, ovd_type, pan, form60_flag
    - POL-KYC (POL): policy_text
- **Test:**
    1. Population: every holder or operator other than the first holder (holder_role joint, mandate, POA, signatory).
    2. Exception: holder or operator with no cust_id, or kyc_status not complete, or no OVD and no PAN / Form 60.
    3. Exception: operator role not among the circumstances in the policy (16(8)).
- **Not complied if:** 1 or more exceptions.
- **Observation:** In {n} accounts, the customer due diligence procedure had not been followed for {m} joint account holder(s) / person(s) authorised to act on behalf of the account holder, in contravention of paragraphs 16(7) and 16(8) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-13 PAN verified from the issuing authority's database

- **Paragraphs:** 16(10), 41(5)(ii), 43(4), 26(2)(xi), 75
- **Rule:** Every PAN or e-PAN the bank obtains must be verified from the verification facility of the issuing authority, at onboarding, at periodic updation, and in non-face-to-face and V-CIP onboarding.
- **Applies to:** All banks
- **Test type:** data
- **Period:** Customers onboarded or updated during the inspection period
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, pan, pan_verified_flag, pan_verified_date, onboarding_mode, onboarding_date
    - LOG-KYCUPD (REG): cust_id, updation_date, pan_verified_date
- **Test:**
    1. Population: customers with a PAN on record onboarded or updated in the period.
    2. Exception: PAN not verified, or verified after the account was operational.
    3. Exception: PAN fails the format check (5 letters, 4 digits, 1 letter) or its 4th letter does not fit the customer type (P for individuals).
    4. Exception: updation done in the period with no PAN verification date on or after the updation date.
- **Not complied if:** 1 or more exceptions.
- **Observation:** The bank had not verified the PAN of {n} customers (out of {N} customers whose PAN was obtained during {period}) from the verification facility of the issuing authority, in contravention of paragraph(s) {paras_breached} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-14 Digital signature verified on equivalent e-documents

- **Paragraphs:** 16(11), 22
- **Rule:** Where a customer gives an equivalent e-document (for example from DigiLocker), the bank must verify its digital signature under the IT Act, 2000 and take a live photo of the customer.
- **Applies to:** Banks that accept equivalent e-documents
- **Test type:** data, system
- **Period:** Customers onboarded during the inspection period
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, ovd_type, onboarding_mode, onboarding_date
    - INFO-SYSTEM (INFO): system_name, module, parameter, value
- **Test:**
    1. Population: customers whose identity / address document is an equivalent e-document.
    2. Exception: no record of digital signature verification, or no live photo on record.
    3. System: check the onboarding system rejects an e-document whose signature fails.
- **Not complied if:** 1 or more exceptions, or no signature verification facility.
- **Observation:** The bank had not verified the digital signature on the equivalent e-documents obtained from {n} customers, in contravention of paragraphs 16(11) and 22 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-15 GST number verified where available

- **Paragraphs:** 16(12)
- **Rule:** Where GST details of a customer are available, the bank must verify the GST number from the issuing authority's search or verification facility.
- **Applies to:** Banks with customers whose GSTIN is on record
- **Test type:** data
- **Period:** Customers onboarded or updated during the inspection period
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_type, pan, gstin, gstin_verified_flag
- **Test:**
    1. Population: customers with a GSTIN on record.
    2. Exception: not verified; or GSTIN not 15 characters; or the PAN inside the GSTIN (characters 3 to 12) differs from the customer's PAN.
- **Not complied if:** 1 or more exceptions.
- **Observation:** The bank had not verified the GST number of {n} customers from the verification facility of the issuing authority, in contravention of paragraph 16(12) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-16 No denial of banking to disadvantaged persons; reasons recorded for every rejection

- **Paragraphs:** 17
- **Rule:** The bank must not reject an application for opening an account or for periodic updation of KYC without application of mind, and the officer who rejects it must record the reasons. Rejections must not deny access to financially or socially disadvantaged persons or persons with disabilities.
- **Applies to:** All banks
- **Test type:** register
- **Period:** Inspection period
- **Evidence and fields:**
    - REG-REJECT (REG): application_id, application_type, applicant_name, date, rejected_by, rejection_reason
- **Test:**
    1. A rejection register exists (if not, Not complied).
    2. Exception: reason blank or generic ("not eligible", "rejected", "as per policy"), or officer not named.
    3. Exception: reason is disability, lack of a fixed income, or a document the Direction does not require.
- **Not complied if:** No register, or 1 or more exceptions.
- **Observation:** The bank had not recorded the reasons for rejection in {n} out of {N} applications for opening of accounts / periodic updation of KYC rejected during {period}, in contravention of paragraph 17 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-17 STR considered where CDD could not be completed, and no tipping-off

- **Paragraphs:** 16(2), 18
- **Rule:** Where an account was not opened because CDD could not be applied, the bank must consider filing an STR. Where it suspects ML or TF and believes CDD would tip off the customer, it must not pursue CDD and must file an STR with FIU-IND.
- **Applies to:** All banks
- **Test type:** register
- **Period:** Inspection period
- **Evidence and fields:**
    - REG-REJECT (REG): application_id, date, rejection_reason
    - REG-FIU (REG): report_type, period_or_trigger_date, filing_date, accounts_covered
- **Test:**
    1. Population: rejections where the reason is non-cooperation, unreliable documents or suspicion.
    2. Exception: no record that an STR was considered (decision note), or suspicion recorded but no STR filed.
- **Not complied if:** 1 or more exceptions.
- **Observation:** In {n} cases where the bank could not apply the CDD measures / suspected money laundering, the bank neither examined the need for nor filed a Suspicious Transaction Report with FIU-IND, in contravention of paragraphs 16(2) and 18 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

### Chapter IV – Risk Management; V – Customer Identification Procedure

#### R-KYC-18 Every customer placed in a risk category using the prescribed parameters

- **Paragraphs:** 19(1), 19(2), 19(3), 43(6)
- **Rule:** Every customer must be placed in the low, medium or high risk category. The category must be based on the parameters in paragraph 19(3) (identity, social and financial status, nature of business and its location, geography of customer and transactions, products, delivery channels, types of transactions). A customer who meets the bank's own high-risk criteria must not be shown as low or medium risk, and customers onboarded non-face-to-face (other than OTP e-KYC) must be high risk until verified face-to-face or by V-CIP.
- **Applies to:** All banks
- **Test type:** policy, data
- **Period:** Reference date
- **Evidence and fields:**
    - POL-KYC (POL): policy_text
    - DUMP-CUST (DUMP): cust_id, cust_type, constitution, occupation_or_business, annual_income, residence_country, nationality, pep_flag, npo_flag, onboarding_mode, risk_category, risk_category_date
    - DUMP-ACCT (DUMP): account_no, cust_id, product_code, status
    - INFO-SYSTEM (INFO): system_name, module, parameter, value
- **Test:**
    1. Policy: the categorisation method names every 19(3) parameter. System: the CBS applies it (not a single default value for all).
    2. Exception A: customer with an open account and risk_category blank or not L / M / H.
    3. Exception B: customer meeting a high-risk criterion of the bank's own policy (for example PEP, NPO, listed businesses, high-risk countries, non-resident) but categorised L or M.
    4. Exception C: customer onboarded non-face-to-face (CKYCR, DigiLocker, e-document; not OTP e-KYC) and not yet verified face-to-face or by V-CIP, but not categorised H.
    5. Indicator: if almost all customers carry one category or the system default value, report the L / M / H distribution for the inspector to judge whether categorisation is mechanical.
- **Not complied if:** No defined method covering 19(3), or 1 or more exceptions in A to C.
- **Observation (not categorised):** The bank had not categorised {n} customers (out of {N}) into low, medium or high risk categories, in contravention of paragraph 19(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (wrong category):** {n} customers meeting the bank's own criteria for high-risk categorisation ({criteria}) were categorised as low / medium risk, indicating that risk categorisation was not based on the parameters prescribed under paragraph 19(3) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (nftf not high):** {n} customers onboarded in non-face-to-face mode were not categorised as high-risk customers, in contravention of paragraph 43(6) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-19 Risk categorisation reviewed at least once in six months, with monitoring matched to risk

- **Paragraphs:** 40, 40(1)
- **Rule:** The bank must review the risk categorisation of accounts at least once every six months, decide whether enhanced due diligence is needed, and monitor high-risk accounts more intensively than others.
- **Applies to:** All banks
- **Test type:** system, data
- **Period:** Last 2 half-years before the reference date
- **Comparison:** Risk category on the previous inspection reference date against now, to see if any customer ever moved
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, risk_category, risk_category_date, risk_review_date
    - INFO-SYSTEM (INFO): system_name, module, parameter, value
    - REG-ALERT (REG): alert_id, scenario, cust_id, generated_date
- **Test:**
    1. A system or process for six-monthly review exists (demo or review reports).
    2. Exception: customer whose last risk review date is more than 6 months before the reference date.
    3. Exception: no customer changed category in 12 months (review not effective); report as a single exception.
    4. Check that alert scenarios or thresholds are stricter for high-risk accounts than for others.
- **Not complied if:** No periodic review system, 1 or more exceptions in step 2, or step 3 or 4 fails.
- **Observation:** The bank had not reviewed the risk categorisation of {n} customer accounts (out of {N}) during the six months preceding {date}, in contravention of paragraph 40(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-20 Risk category kept confidential from the customer

- **Paragraphs:** 19(4)
- **Rule:** The bank must not reveal a customer's risk category, or the reasons for it, to the customer.
- **Applies to:** All banks
- **Test type:** process
- **Period:** Formats in use on the reference date
- **Evidence and fields:**
    - INFO-FORMS (INFO): format_name, version_date, sample_copy
- **Test:**
    1. Inspect passbook, statement, mobile and internet banking screens, letters and SMS templates.
    2. Exception: any customer-facing output that shows the risk category or the reason for it.
- **Not complied if:** Any exception.
- **Observation:** The bank disclosed the risk categorisation of its customers through {channel}, in contravention of paragraph 19(4) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-21 Customers identified for walk-in, non-account and structured transactions of ₹50,000 and above

- **Paragraphs:** 20(2), 20(3), 20(4), 20(5), 20(6), 73(2)(i)(b), 76(1)
- **Rule:** The bank must identify the customer for any walk-in transaction of ₹50,000 or more (single or connected), for any international money transfer for a non-account holder, for sale of its own or third-party products, card dues or prepaid / travel card loading above ₹50,000, and whenever it doubts earlier identification data. Where a customer appears to split transactions below ₹50,000 to avoid identification, the bank must identify the customer.
- **Applies to:** All banks
- **Test type:** data
- **Period:** Inspection period
- **Evidence and fields:**
    - DUMP-REMIT (DUMP): instrument_type, issue_date, amount, purchaser_name, purchaser_pan, payment_mode, walk_in_flag, id_document_ref
    - REG-TPP (REG): sale_date, product, customer_type, cust_id_or_walk_in_id, amount, pan
    - DUMP-WIRE (DUMP): txn_date, amount, originator_name, originator_account, originator_address_or_id, domestic_or_cross_border
    - DUMP-CUST (DUMP): id_doubt_date, reidentification_date
- **Test:**
    1. Walk-in transactions of ₹50,000 or more with no identification record.
    2. Connected walk-in transactions: same purchaser (name + PAN / phone / ID) on the same or consecutive days adding up to ₹50,000 or more, each below ₹50,000, with no identification.
    3. Cross-border transfers for non-account holders with no identification.
    4. Product sales above ₹50,000 with no identification.
    5. Customers where the bank recorded a doubt about identity data (returned mail, failed PAN or Aadhaar verification, name mismatch, fraud report) and did not identify the customer again (20(3)).
- **Not complied if:** 1 or more cases. Step 5 fails or finds 1 or more cases (sub-item check).
- **Observation:** The bank had undertaken {n} transactions aggregating ₹{amount} for walk-in customers, each / together amounting to ₹50,000 and above (including {m} cases of transactions apparently structured below ₹50,000), without identifying the customers, in contravention of paragraph(s) {paras_breached} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-22 Reliance on CDD by a third party or intermediary only within the conditions

- **Paragraphs:** 21, 45(5), 45(6)
- **Rule:** Where the bank relies on CDD done by a third party or professional intermediary, it must obtain the CDD records at once (from the third party or CKYCR), be satisfied the third party will give documents on request, ensure the third party is regulated and has CDD and record-keeping measures, and ensure it is not based in a high-risk jurisdiction. The bank remains responsible for CDD and any EDD.
- **Applies to:** Banks that rely on third-party CDD
- **Test type:** register
- **Period:** Inspection period
- **Evidence and fields:**
    - REG-RELIANCE (REG): cust_id, third_party_name, third_party_regulator, third_party_country, records_obtained_date, undertaking_ref, edd_done_date
    - DUMP-CUST (DUMP): cust_id, onboarding_date, onboarding_mode, risk_category, pep_flag
- **Test:**
    1. Population: customers onboarded relying on third-party CDD.
    2. Exception: records obtained after the onboarding date or not at all.
    3. Exception: third party not regulated, or located in a FATF-listed jurisdiction.
    4. No undertaking or arrangement that the third party will give copies of identification data and other CDD documents on request without delay (21(2)).
    5. Customers onboarded on third-party CDD who carry high-risk indicators (PEP, high-risk country, high risk category) with no EDD of the bank's own (21(5), 45(6)).
- **Not complied if:** 1 or more exceptions. Any of steps 4 to 5 fails or finds 1 or more cases (sub-item checks).
- **Observation:** In {n} cases, the bank relied on customer due diligence done by third parties without {condition_failed}, in contravention of paragraph 21 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

### Chapter VI A – CDD Procedure in case of Individuals

#### R-KYC-23 Aadhaar used lawfully (authentication, offline verification, redaction and the exception database)

- **Paragraphs:** 22, 26(2)(vii)
- **Rule:** Where a customer gives an Aadhaar number, the bank must authenticate it through UIDAI e-KYC. Where proof of possession of Aadhaar is given and offline verification is possible, the bank must carry it out; otherwise it must use digital KYC. Where authentication is not required, the Aadhaar number must be redacted or blacked out. Every case of exception handling for beneficiaries who cannot complete e-KYC must be done by a bank official, recorded in a centralised exception database, and covered by concurrent audit.
- **Applies to:** All banks
- **Test type:** data, register
- **Period:** Customers onboarded during the inspection period
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, aadhaar_reference, ovd_type, onboarding_mode, onboarding_date
    - REG-EXCEPT (REG): cust_id, exception_date, grounds, method_used, authorising_official, concurrent_audit_date
    - INFO-SYSTEM (INFO): system_name, module, parameter, value
    - REG-REJECT (REG): application_id, date, rejection_reason
- **Test:**
    1. Customers with an Aadhaar number on record and no e-KYC authentication reference.
    2. Proof of possession of Aadhaar accepted with no offline verification and no digital KYC record.
    3. Full 12-digit Aadhaar numbers stored in CBS fields or document images where authentication was not required (scan text fields for 12-digit patterns; sample images).
    4. Exception database exists; each exception case has grounds, customer details and authorising official, and was covered by concurrent audit.
    5. Account refused or delayed because the customer did not give an Aadhaar number, where the customer did not seek a benefit or subsidy under section 7 of the Aadhaar Act (22(6) Explanation 4; check the rejection register and the policy).
- **Not complied if:** 1 or more cases in steps 1 to 3, or step 4 fails. Step 5 fails or finds 1 or more cases (sub-item check).
- **Observation (not authenticated):** The bank had not carried out authentication of the Aadhaar number of {n} customers using UIDAI's e-KYC authentication facility / offline verification, in contravention of paragraph 22 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (not redacted):** The bank was storing the full Aadhaar number of {n} customers in its records without redaction, though authentication was not required, in contravention of Explanation 1 to paragraph 22 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (exception db):** The bank had not recorded {n} cases of exception handling in a centralised exception database / had not subjected them to concurrent audit, in contravention of paragraph 22 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-24 Digital KYC done only through the bank's controlled application, with the prescribed safeguards

- **Paragraphs:** 23
- **Rule:** Digital KYC must be done only through the bank's authenticated application with controlled access. The live photo must be watermarked (CAF number, GPS, officer name and code, date and time). The customer signs by an OTP sent to the customer's own mobile, never the officer's. The officer gives an OTP-verified declaration, checks the CAF against the documents, digitally signs it, and uploads the signed CAF.
- **Applies to:** Banks that use digital KYC
- **Test type:** system, data
- **Period:** Inspection period
- **Evidence and fields:**
    - LOG-DKYC (REG): caf_no, cust_id, officer_id, gps, capture_timestamp, customer_otp_mobile, officer_mobile, officer_declaration_otp_time, activation_officer, activation_date, transaction_ref_id
    - INFO-SYSTEM (INFO): system_name, module, parameter, value, demo_date
    - DUMP-CUST (DUMP): cust_id, mobile_no, staff_flag
    - INFO-FILES (INFO): cust_id, file_type, file_contents
- **Test:**
    1. System demo: login-id plus password or OTP access; live capture only (no upload of saved photos); watermark fields present.
    2. Exception A: customer OTP sent to a mobile number registered to a bank officer or staff member (match against staff mobile list).
    3. Exception B: CAF with no officer declaration OTP, no GPS or no watermark.
    4. Exception C: account activated by the same officer who captured the KYC (no activation request to a separate officer), or before the CAF was signed and uploaded.
    5. Where a relative's mobile was used, check it is noted on the CAF.
    6. Sample CAFs: the GPS co-ordinates in the watermark do not match the branch or the recorded visit location, or the document image is of a photocopy or a screen rather than the original OVD (23(3), 23(6)).
    7. Sample photographs: customer photo not live, background not white, customer or document not clearly readable, document not photographed from above (23(5) to 23(7)).
    8. Sample CAFs: entries differ from the document image, mandatory fields blank, the officer's check under 23(12) not recorded, or the CAF not digitally signed by the officer and not scanned and uploaded with the customer's signature or thumb impression (23(8), 23(12), 23(13)).
- **Not complied if:** Step 1 fails, or 1 or more exceptions. Any of steps 6 to 8 fails or finds 1 or more cases (sub-item checks).
- **Observation:** In {n} cases of digital KYC, {defect} (for instance, the OTP for customer signature was sent to the mobile number of the bank's authorised officer in {m} cases), in contravention of paragraph 23 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-25 Aadhaar OTP e-KYC (non-face-to-face) accounts kept within limits and converted within one year

- **Paragraphs:** 24
- **Rule:** Accounts opened by Aadhaar OTP e-KYC in non-face-to-face mode need the customer's specific consent and a declaration that no other such account exists with any RE. Aggregate deposit balance must not exceed ₹1 lakh and aggregate credits in a financial year must not exceed ₹2 lakh. Only term loans up to ₹50,000 in a year are allowed. Full CDD (paragraph 22 or V-CIP) must be done within one year; otherwise deposit accounts are closed and loan accounts get no further debits. CKYCR uploads must flag such accounts, and the bank must have alerts for breaches.
- **Applies to:** Banks that open accounts by Aadhaar OTP e-KYC
- **Test type:** data, system
- **Period:** Inspection period, and the last 2 financial years for the credit limit
- **Evidence and fields:**
    - DUMP-ACCT (DUMP): account_no, cust_id, account_type, onboarding_mode, open_date, status, balance, sanction_amount, close_date, operation_ceased_flag
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr
    - DUMP-CUST (DUMP): cust_id, onboarding_mode, last_kyc_update_date, aadhaar_linked_mobile, mobile_no
    - LOG-CKYC (REG): cust_id, upload_date, nftf_otp_flag
    - INFO-SYSTEM (INFO): system_name, module, parameter, value
- **Test:**
    1. Population: customers with any account opened by OTP e-KYC, non-face-to-face.
    2. Balance: sum of deposit balances per customer above ₹1,00,000 on any day, and operations not ceased.
    3. Credits: sum of credits across deposit accounts per customer per financial year above ₹2,00,000.
    4. Loans: any non-term loan, or term loans sanctioned above ₹50,000 in a year.
    5. One year: accounts older than one year with no full CDD; deposit account not closed, or loan account allowed a debit.
    6. Consent and no-other-account declaration missing; CKYCR upload without the OTP e-KYC flag.
    7. System: alerts exist for these limits.
    8. Transaction alerts or OTPs sent to a mobile number other than the one registered with Aadhaar (24(2)).
- **Not complied if:** 1 or more cases in steps 2 to 6, or no alert system (step 7). Step 8 fails or finds 1 or more cases (sub-item check).
- **Observation:** In {n} accounts opened using Aadhaar OTP based e-KYC in non-face-to-face mode, the bank {breach} (balance / credit limits breached in {a} accounts; accounts continued beyond one year without CDD in {b} accounts), in contravention of paragraph 24 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-26 V-CIP infrastructure meets the minimum standards

- **Paragraphs:** 25, 26(1)
- **Rule:** If the bank uses V-CIP, the infrastructure must be housed in its own premises and network, with any cloud data owned by the bank and transferred to its servers at once; end-to-end encryption; consent recorded alteration-proof; no connections from outside India or spoofed IPs; GPS, date and time on recordings; liveness and face-match; regular updates after forged identity cases (reported as cyber events); VAPT and security audit by CERT-In empanelled auditors, and functional testing, before roll-out and periodically, with critical gaps closed first.
- **Applies to:** Banks that use V-CIP
- **Test type:** system, policy
- **Period:** Since V-CIP was rolled out; tests in the last 12 months
- **Evidence and fields:**
    - INFO-SYSTEM (INFO): system_name, module, parameter, value, demo_date
    - AUD (AUD): report_type, period_covered, auditor, date, kyc_findings, compliance_status
    - AGR (AGR): counterparty, agreement_type, data_ownership_clause, date
    - LOG-VCIP (REG): session_id, consent_record_ref
    - INFO-FILES (INFO): cust_id, file_type, file_contents
- **Test:**
    1. Hosting and network: in-house; cloud contract gives data ownership to the bank and immediate transfer.
    2. VAPT and security audit by a CERT-In empanelled auditor before roll-out and at the periodicity the bank's policy sets; critical gaps closed before go-live.
    3. Functional and performance testing of the application and APIs before go-live.
    4. Demo: IP geo-fencing, GPS and time stamp on video, liveness and face-match.
    5. Forged identity cases detected through V-CIP reported as cyber events.
    6. End-to-end encryption standard documented; customer consent recorded in an auditable, alteration-proof form (sample sessions) (26(1)(ii)).
    7. Sample recordings: video quality does not allow identification beyond doubt; liveness check turned down a customer only for being unable to make gestures, ignoring special needs (26(1)(iv), 26(1)(v) Explanation).
- **Not complied if:** Any of steps 1 to 5 fails. Any of steps 6 to 7 fails or finds 1 or more cases (sub-item checks).
- **Observation:** The V-CIP infrastructure of the bank did not meet the minimum standards in that {defect}, in contravention of paragraph 26(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-27 V-CIP sessions follow the procedure, and records are kept in India

- **Paragraphs:** 26(2), 26(3), 25(1)
- **Rule:** Each V-CIP must follow the bank's SOP and be done by trained officials. Aadhaar XML / QR must not be older than three working days, the video must be within three working days of obtaining identity data, a clear PAN image must be captured and PAN verified (no printed e-documents), prompting must lead to rejection, and BC assistance must be recorded. Accounts opened by V-CIP become operational only after concurrent audit. Recordings and data must be stored in India with activity logs.
- **Applies to:** Banks that use V-CIP
- **Test type:** data, policy
- **Period:** Inspection period
- **Evidence and fields:**
    - LOG-VCIP (REG): session_id, cust_id, official_id, session_date, id_method, aadhaar_xml_or_qr_date, ckyc_download_date, pan_image_flag, pan_verified_flag, bc_assisted_flag, bc_id, result, concurrent_audit_date, account_activation_date, storage_location, video_file_count, call_dropped_flag, fresh_session_flag, negative_list_check_flag, current_address_record_flag, economic_profile_confirmed_flag, recording_timestamp_flag, activity_log_ref
    - POL-OTHER (POL): policy_name, policy_text, approval_date
    - REG-HR (REG): employee_id, role, training_course, training_date
    - INFO-FILES (INFO): cust_id, file_type, file_contents
    - DUMP-CUST (DUMP): constitution
- **Test:**
    1. SOP for V-CIP exists; officials who ran sessions are trained.
    2. Aadhaar XML / QR date more than 3 working days before the session.
    3. Session more than 3 working days after identity data was obtained (CKYCR / Aadhaar / e-document).
    4. No PAN image (unless e-PAN) or PAN not verified.
    5. Account activated before the concurrent audit date, or no concurrent audit.
    6. BC-assisted sessions without BC details.
    7. Recordings stored outside India, without date and time stamp, or not retrievable by date; no activity log with the official's credentials (26(3)).
    8. Sessions with more than one video file that were not restarted as a fresh session, or a call drop not followed by a fresh session (26(2)(ii)).
    9. Sample recordings: the same fixed question set in every session, or prompting at the customer end that did not lead to rejection (26(2)(iii), 26(2)(iv)).
    10. Approved sessions with no check of existing customer, earlier rejection or negative list in the workflow (26(2)(v)).
    11. Session with no audio-video recording or customer photograph, or identification by a mode other than the four permitted: OTP e-KYC, offline Aadhaar, CKYCR download, equivalent e-document or DigiLocker (26(2)(vi)).
    12. Current address differs from the OVD with no record of the current address; economic and financial profile not confirmed in the session (26(2)(x)).
    13. Sample recordings: printed copy of an e-document or e-PAN shown; photograph or identification details in Aadhaar / OVD and PAN not matching the customer (26(2)(xii), 26(2)(xiii)).
    14. Proprietorship firms onboarded by V-CIP without equivalent e-documents of the activity proofs (25(1) proviso).
- **Not complied if:** Step 1 fails, or 1 or more cases in steps 2 to 7. Any of steps 8 to 14 fails or finds 1 or more cases (sub-item checks).
- **Observation:** In {n} accounts opened through V-CIP, the bank {defect} (for instance, {m} accounts were made operational before concurrent audit), in contravention of paragraph 26(2) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-28 Small accounts operated within limits and conditions

- **Paragraphs:** 27, 4(1)(xix)
- **Rule:** Small accounts are savings accounts with aggregate credits up to ₹1 lakh a financial year, withdrawals and transfers up to ₹10,000 a month, and balance up to ₹50,000 (Government grants, welfare benefits and procurement payments excluded from the balance limit). They need a self-attested photo and a designated officer's certificate, may be opened only at CBS-linked branches, may run 12 months (another 12 months if the holder shows an OVD application), must not receive foreign remittances until full CDD, and need full CDD on suspicion. The bank must check limits before allowing each transaction.
- **Applies to:** Banks that open small accounts
- **Test type:** data, system
- **Period:** Inspection period, by financial year and by month
- **Evidence and fields:**
    - DUMP-ACCT (DUMP): account_no, cust_id, product_code, account_type, branch_code, open_date, status, balance, prisoner_flag, jail_address_proof_date
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr, mode, counterparty_country, narration
    - DUMP-CUST (DUMP): cust_id, kyc_status, ovd_type
    - INFO-SYSTEM (INFO): system_name, module, parameter, value
    - REG-ALERT (REG): account_no, disposition, str_ref
- **Test:**
    1. Population: accounts with the small account product code.
    2. Credits above ₹1,00,000 in a financial year; debits above ₹10,000 in a calendar month; balance above ₹50,000 on any day (excluding Government grant / welfare / procurement credits).
    3. Foreign remittance credited.
    4. Still operational more than 12 months after opening with no OVD-application evidence, or more than 24 months without full CDD.
    5. Opened at a non-CBS branch; no photo or officer certificate (sample).
    6. System: transactions are blocked before a limit is breached.
    7. Accounts of prisoners: no certificate of the officer-in-charge of the jail, or account operated after a year without the annual address proof from the jail (27(4)(ii) proviso).
    8. Small accounts with an alert or STR (suspicion) where identity was not then established under paragraph 22 or by V-CIP (27(4)(viii)).
- **Not complied if:** 1 or more cases in steps 2 to 5, or step 6 fails. Any of steps 7 to 8 fails or finds 1 or more cases (sub-item checks).
- **Observation:** In {n} small accounts, the bank allowed {breach} (credits beyond ₹1 lakh in {a}, monthly withdrawals beyond ₹10,000 in {b}, balance beyond ₹50,000 in {c}, operation beyond the permitted period in {d} accounts), in contravention of paragraph 27 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-29 Account transferred between branches only with KYC complete and not due

- **Paragraphs:** 28
- **Rule:** A branch may rely on KYC done by another branch on transfer only where full KYC was completed and periodic updation is not due. Otherwise KYC must be completed on transfer.
- **Applies to:** All banks with more than one branch
- **Test type:** data
- **Period:** Inspection period
- **Evidence and fields:**
    - DUMP-ACCT (DUMP): account_no, cust_id, transfer_from_branch, transfer_date
    - DUMP-CUST (DUMP): cust_id, kyc_status, risk_category, last_kyc_update_date
- **Test:**
    1. Population: accounts transferred in the period.
    2. Exception: KYC incomplete, or periodic updation overdue (as in R-KYC-35) on the transfer date, and no updation done at transfer.
- **Not complied if:** 1 or more exceptions.
- **Observation:** The bank transferred {n} accounts to other branches without completing KYC / though periodic updation of KYC was due, in contravention of paragraph 28 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

### Chapter VI B-E – Proprietary firms, Legal Entities, Beneficial Owner, On-going Due Diligence

#### R-KYC-30 Sole proprietary firm accounts have the proprietor's CDD and two activity proofs

- **Paragraphs:** 29, 30, 31
- **Rule:** For a sole proprietary firm the bank must do CDD of the proprietor and obtain two of the activity proofs in paragraph 30 in the firm's name. Only one proof is acceptable where the bank is satisfied two cannot be given, and then it must carry out and record a contact point verification of the business at its address.
- **Applies to:** Banks with proprietary firm accounts
- **Test type:** data
- **Period:** Accounts opened during the inspection period (all, or a sample of document files)
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_type, constitution, kyc_status, ovd_type, pan
    - DUMP-ACCT (DUMP): account_no, cust_id, holder_role, open_date
    - INFO-FORMS (INFO): format_name, sample_copy
- **Test:**
    1. Population: accounts with constitution sole proprietorship.
    2. Exception: proprietor not linked as a customer with complete CDD.
    3. Exception: fewer than two activity proofs, and for one proof, no contact point verification record.
- **Not complied if:** 1 or more exceptions.
- **Observation:** In {n} accounts of sole proprietary firms, the bank {defect} (two proofs of business / activity not obtained and no contact point verification carried out in {m} cases), in contravention of paragraphs 29 to 31 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-31 Legal entity accounts have the prescribed certified documents

- **Paragraphs:** 32, 33, 34, 35, 36
- **Rule:** For a company, partnership firm, trust, unincorporated association or other juridical person, the bank must obtain the certified documents paragraphs 32 to 36 list for that constitution, including PAN (or Form 60 where allowed), the authority to transact and CDD of the persons who transact for it. Trustees must disclose their status.
- **Applies to:** Banks with non-individual customers
- **Test type:** data
- **Period:** Accounts opened during the inspection period; document check on a sample of files
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_type, constitution, pan, form60_flag, address_current, kyc_status, trustee_status_declared_flag
    - DUMP-ACCT (DUMP): account_no, cust_id, holder_role, open_date
    - INFO-FORMS (INFO): format_name, sample_copy
- **Test:**
    1. Build a document checklist for each constitution from paragraphs 32 (company), 33 (partnership), 34 (trust), 35 (association / body of individuals), 36 (other juridical persons).
    2. Exception: entity with no PAN (or Form 60 where the paragraph allows it).
    3. Exception: no authorised signatory / POA holder linked with complete CDD.
    4. Sample of files: any listed document missing.
    5. Trust accounts, and transactions by trustees under 20(2), (5) and (6), with no declaration by the trustees of their status at the start (36(3) proviso).
- **Not complied if:** 1 or more exceptions. Step 5 fails or finds 1 or more cases (sub-item check).
- **Observation:** The bank had opened {n} accounts of legal entities without obtaining {missing_documents}, in contravention of paragraph(s) {paras_breached} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-32 Beneficial owners of legal persons identified and verified

- **Paragraphs:** 37, 4(1)(iv), 45(4)
- **Rule:** For every customer that is not a natural person, the bank must identify the beneficial owners using the thresholds in paragraph 4(1)(iv) (more than 10% for companies and partnerships, more than 15% for associations, settlor / trustee / 10% beneficiaries for trusts, or the senior managing official where no one qualifies) and take reasonable steps to verify their identity. Listed entities and their subsidiaries are exempt. For trust, nominee or fiduciary accounts, the persons on whose behalf the customer acts must be identified. Beneficial owners behind intermediary sub-accounts or co-mingled funds must be identified.
- **Applies to:** Banks with non-individual customers
- **Test type:** data
- **Period:** Non-individual customers with accounts open on the reference date
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_type, constitution, kyc_status, listed_entity_flag, listing_evidence_ref
    - DUMP-ACCT (DUMP): account_no, cust_id, holder_role
    - REG-RELIANCE (REG): cust_id, account_type, sub_account_bo_identified
    - INFO-FILES (INFO): cust_id, file_type, file_contents
- **Test:**
    1. Population: non-individual customers that are not listed entities or their subsidiaries.
    2. Exception: no beneficial owner linked (holder_role BO), and no senior managing official recorded.
    3. Exception: beneficial owner linked but without complete CDD.
    4. Intermediary / pooled accounts where beneficial owners of sub-accounts are not identified.
    5. Customers treated as exempt from beneficial owner identification as listed entities or their subsidiaries, with no evidence of the listing (37(1)).
    6. Trust, nominee or fiduciary accounts with no evidence of the identity of the trustee / nominee / intermediary and of the persons for whom they act, or no details of the arrangement (37(2); sample of files).
- **Not complied if:** 1 or more exceptions. Any of steps 5 to 6 fails or finds 1 or more cases (sub-item checks).
- **Observation:** The bank had not identified / verified the beneficial owners in respect of {n} accounts of legal entities (out of {N}), in contravention of paragraph 37 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-33 Ongoing due diligence through a transaction monitoring system that covers the mandated patterns

- **Paragraphs:** 38, 39, 54
- **Rule:** The bank must monitor transactions against its knowledge of the customer, business, risk profile and source of funds, through software that generates alerts when transactions do not fit the customer's risk category and profile. Monitoring must at least cover: large and complex transactions (including RTGS) with unusual patterns; transactions above thresholds set for account categories; high turnover inconsistent with the balance; and third-party cheques or drafts deposited in existing or new accounts followed by large cash withdrawals. Alerts must be reviewed and closed with reasons.
- **Applies to:** All banks
- **Test type:** system, register, data
- **Period:** Inspection period
- **Comparison:** Alerts per month in the period, and against the previous year, to see if monitoring is live
- **Evidence and fields:**
    - INFO-SYSTEM (INFO): system_name, module, parameter, value, demo_date
    - REG-ALERT (REG): alert_id, scenario, account_no, cust_id, generated_date, reviewed_by, closed_date, disposition, rationale, str_ref
    - DUMP-TXN (DUMP): txn_id, account_no, txn_date, amount, dr_cr, mode, channel, instrument_no, counterparty_name
    - DUMP-CUST (DUMP): cust_id, risk_category, occupation_or_business, annual_income
- **Test:**
    1. Software in use; list its scenarios. Each of the four patterns in 39(1) to (4) has at least one scenario. Thresholds depend on risk category / profile.
    2. Alerts generated in the period (none at all means monitoring is not working).
    3. Alerts open beyond the bank's own closure timeline, or closed with no rationale.
    4. Re-perform: run the four patterns on the transaction dump (see scenario rules) and count accounts that should have raised an alert but did not.
- **Not complied if:** No software, a pattern not covered, no alerts in the period, or 1 or more cases in steps 3 and 4.
- **Observation (system gap):** The transaction monitoring system of the bank did not generate alerts for {patterns_missing}, in contravention of paragraphs 39 and 54 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (not monitored):** The bank did not monitor {n} accounts in which {pattern} was observed (aggregating ₹{amount}), as the same were not captured by its transaction monitoring system, in contravention of paragraphs 38 and 39 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (alerts pending):** {n} alerts generated by the AML system during {period} were pending / closed without recording the rationale, indicating ineffective ongoing due diligence, in contravention of paragraph 38 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-34 Accounts of marketing and multi-level marketing firms closely monitored and red flags reported

- **Paragraphs:** 40(2)
- **Rule:** The bank must closely monitor accounts of marketing firms, especially MLM companies. Where a company seeks a large number of cheque books, receives many small deposits (mostly cash) across the country into one account, or issues many cheques of similar amounts or dates, the bank must immediately report it to RBI and FIU-IND.
- **Applies to:** Banks with accounts of marketing / MLM firms
- **Test type:** data, register
- **Period:** Inspection period
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_type, occupation_or_business
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr, mode, instrument_no, channel
    - COM-AUTH (COM): authority, subject, sent_date
- **Test:**
    1. Population: customers whose business is marketing, direct selling or MLM.
    2. Red flags: cheque books issued well above peers; many small cash credits from many branches / places; many cheques of similar amount or date.
    3. Exception: red flag present but no report to RBI and FIU-IND, or account not under close monitoring.
- **Not complied if:** 1 or more exceptions.
- **Observation:** The bank did not report to RBI and FIU-IND {n} accounts of marketing / MLM firms in which {red_flag} was observed, in contravention of paragraph 40(2) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-35 Periodic updation of KYC within the mandated periodicity

- **Paragraphs:** 41(1), 41(2)
- **Rule:** The bank must update KYC at least once in 2 years for high-risk, 8 years for medium-risk and 10 years for low-risk customers, counted from account opening or the last updation, and document this periodicity in its Board-approved policy. For a low-risk individual whose updation falls due, the bank must allow transactions and complete updation within one year of the due date or by 30 June 2026, whichever is later, and keep the account under regular monitoring.
- **Applies to:** All banks
- **Test type:** data, policy
- **Period:** As on the reference date
- **Comparison:** Overdue count against the previous inspection reference date, by risk category
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_type, risk_category, last_kyc_update_date, onboarding_date
    - DUMP-ACCT (DUMP): account_no, cust_id, open_date, status
    - LOG-KYCUPD (REG): cust_id, updation_date, due_date
    - POL-KYC (POL): policy_text
- **Test:**
    1. Base date = last updation date, or the earliest open date of the customer's accounts if never updated.
    2. Due date = base date + 2 years (H), 8 years (M) or 10 years (L), or the shorter period in the bank's policy.
    3. Overdue when the reference date is after the due date.
    4. Low-risk individuals: count as a breach only when the reference date is after the later of (due date + 1 year) and 30 June 2026.
    5. Report counts and outstanding balances for H, M and L separately, the oldest overdue case, and branch-wise pendency.
- **Not complied if:** 1 or more overdue customers, or periodicity not documented in the policy.
- **Observation:** The bank had not carried out periodic updation of KYC in respect of {n_H} high-risk customers (out of {N_H}), {n_M} medium-risk customers (out of {N_M}) and {n_L} low-risk customers (out of {N_L}) within the mandated periodicity of two, eight and ten years respectively, as on {date}, in contravention of paragraph 41(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025. In {n_old} cases, the updation was overdue by more than {k} years.

#### R-KYC-36 Updation of individual customers done by the prescribed method and recorded

- **Paragraphs:** 41(3), 41(5)(i), 41(5)(iii), 64(9)
- **Rule:** For individuals with no change, a self-declaration through a registered channel is enough. For a change of address only, the new address must be confirmed positively within two months. BC-collected declarations must be recorded electronically and acknowledged. On a minor becoming major, a fresh photo and current- standard CDD documents are needed. Where e-KYC is used for updation, the Aadhaar-authenticating mobile must match the mobile in the customer profile. In every updation the bank must hold documents to current CDD standards (fresh KYC if documents have expired), acknowledge receipt with the date, update records promptly, and send the customer an intimation with the date of updation.
- **Applies to:** All banks
- **Test type:** data
- **Period:** Updations done during the inspection period
- **Evidence and fields:**
    - LOG-KYCUPD (REG): cust_id, updation_date, mode, channel, change_type, self_declaration_ref, documents_obtained, ack_given_date, intimation_sent_date, address_verified_date, processed_by, declaration_source_contact, bc_id, biometric_auth_ref
    - DUMP-CUST (DUMP): cust_id, date_of_birth, minor_flag, ovd_type, ovd_expiry_date, mobile_no
- **Test:**
    1. Address-change updations with no positive confirmation, or confirmation more than 2 months after the declaration.
    2. Updations with no acknowledgement date, or no intimation to the customer with the updation date.
    3. Updations where the OVD on record had expired but no fresh onboarding-level KYC was done.
    4. Customers who turned 18 before the reference date, account opened as minor, with no fresh photo / CDD after turning major.
    5. e-KYC updations where the authenticating mobile differs from the profile mobile.
    6. Self-declarations received through BCs not recorded in the bank's system.
    7. Self-declarations received through a channel that 41(3)(i) and (ii) do not allow, such as an email or mobile number not registered with the bank (41(3)(i), 41(3)(ii)).
    8. Updations through a BC with no biometric e-KYC authentication record (where the electronic option exists), or no acknowledgement given to the customer (41(3)(iv)).
- **Not complied if:** 1 or more cases in steps 1 to 6. Any of steps 7 to 8 fails or finds 1 or more cases (sub-item checks).
- **Observation:** In {n} cases of updation / periodic updation of KYC carried out during {period}, the bank {defect}, in contravention of paragraph(s) {paras_breached} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-37 Updation of non-individual customers, with beneficial ownership refreshed

- **Paragraphs:** 41(4)
- **Rule:** For a legal entity with no change, the bank must obtain a self-declaration from an authorised official or a board resolution and confirm that beneficial ownership information is accurate and current. Where there is any change, the bank must redo KYC as for onboarding a new legal entity.
- **Applies to:** Banks with non-individual customers
- **Test type:** data
- **Period:** Updations done during the inspection period
- **Evidence and fields:**
    - LOG-KYCUPD (REG): cust_id, updation_date, change_type, self_declaration_ref, documents_obtained
    - DUMP-CUST (DUMP): cust_id, cust_type, constitution
- **Test:**
    1. Population: updations of non-individual customers.
    2. Exception: no self-declaration or resolution; no record that beneficial ownership was checked.
    3. Exception: change recorded but onboarding-level documents not obtained.
- **Not complied if:** 1 or more exceptions.
- **Observation:** In {n} cases of periodic updation of KYC of legal entity customers, the bank did not {defect}, in contravention of paragraph 41(4) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-38 Advance intimations and reminders sent for periodic updation, and customers told to report changes

- **Paragraphs:** 41(6), 41(7)
- **Rule:** Before the KYC due date the bank must send at least three advance intimations, at least one by letter. After the due date, for customers who have not complied, it must send at least three reminders, at least one by letter. Each must be recorded against the customer in the bank's system. This applies from 1 January 2026 at the latest. The bank must also advise customers to submit updated documents within 30 days of any change.
- **Applies to:** All banks
- **Test type:** data, register
- **Period:** Customers whose KYC fell due on or after 1 January 2026, up to the reference date
- **Evidence and fields:**
    - REG-NOTICE (REG): cust_id, notice_kind, channel, sent_date, kyc_due_date, delivery_status, letter_dispatch_ref
    - DUMP-CUST (DUMP): cust_id, risk_category, last_kyc_update_date
    - INFO-FORMS (INFO): format_name, sample_copy
- **Test:**
    1. Population: customers with a due date (as in R-KYC-35) from 1 January 2026 to the reference date.
    2. Advance: count intimations sent before the due date; exception if fewer than 3, or none by letter.
    3. Reminders: for customers still not updated after the due date, count reminders after it; exception if fewer than 3, or none by letter (allow reasonable time after the due date before counting).
    4. Exception: notices not recorded in the system (only a bulk SMS file or no customer-level record).
    5. Check account opening forms or customer communications contain the 30-day advice (41(6)).
- **Not complied if:** 1 or more customers in steps 2 to 4, or no 30-day advice.
- **Observation:** The bank had not issued the requisite advance intimations / reminders, including at least one by letter, to {n} customers (out of {N}) whose periodic updation of KYC fell due between {from} and {to}, in contravention of paragraph 41(7) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-39 PAN or Form 60 obtained from existing customers, with notice before ceasing operations

- **Paragraphs:** 42
- **Rule:** Existing customers must give PAN, e-PAN or Form 60 by the date the Central Government notifies; otherwise the bank must temporarily cease operations (loan accounts: credits only) until they do. Before ceasing, the bank must give an accessible notice and a hearing. Customers unable to comply due to illness, injury or infirmity get the relaxation in the policy with enhanced monitoring. Customers who refuse in writing must have their accounts closed after identification and settlement.
- **Applies to:** All banks, from the date notified by the Central Government
- **Test type:** data
- **Period:** Inspection period, after the notified date
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, pan, form60_flag, risk_category, pan_refusal_date
    - DUMP-ACCT (DUMP): account_no, cust_id, account_type, status, operation_ceased_flag, close_date, close_reason
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr
    - COM-AUTH (COM): subject, sent_date
- **Test:**
    1. Population: customers with neither PAN nor Form 60 after the notified date.
    2. Exception: operations not ceased (debits in deposit accounts, debits in loan accounts), unless covered by the policy relaxation.
    3. Exception: operations ceased with no prior notice and hearing record.
    4. Exception: relaxation accounts not under enhanced monitoring.
    5. Customers who said in writing that they will not give PAN or Form 60, whose account was not closed after settling obligations and identifying the customer (42 second proviso).
- **Not complied if:** 1 or more exceptions. Step 5 fails or finds 1 or more cases (sub-item check).
- **Observation:** The bank allowed operations in {n} accounts of existing customers who had not submitted PAN / Form No. 60 by the notified date, in contravention of paragraph 42 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

### Chapter VI F – Enhanced and Simplified Due Diligence

#### R-KYC-40 Enhanced due diligence for non-face-to-face onboarding

- **Paragraphs:** 43
- **Rule:** For accounts opened non-face-to-face (CKYCR, DigiLocker, e-documents, certified copies for NRIs / PIOs; not OTP e-KYC under paragraph 24), the bank must offer V-CIP first where it has it; allow transactions only from the mobile number used at opening; confirm the current address positively before allowing operations; obtain and verify PAN; ensure the first transaction is a credit from the customer's own KYC-complied bank account; and treat the customer as high risk with enhanced monitoring until identity is verified face-to-face or by V-CIP.
- **Applies to:** Banks that onboard customers non-face-to-face
- **Test type:** data
- **Period:** Accounts opened during the inspection period
- **Evidence and fields:**
    - DUMP-ACCT (DUMP): account_no, cust_id, onboarding_mode, open_date
    - DUMP-CUST (DUMP): cust_id, onboarding_mode, pan, pan_verified_flag, risk_category, mobile_no
    - DUMP-TXN (DUMP): account_no, txn_id, txn_date, txn_time, amount, dr_cr, mode, counterparty_name, counterparty_account, counterparty_ifsc
    - LOG-KYCUPD (REG): cust_id, address_verified_date
    - REG-MOBCHG (REG): cust_id, old_mobile, new_mobile, effective_date
    - INFO-SYSTEM (INFO): system_name, module, parameter, value, demo_date
- **Test:**
    1. Population: accounts with a non-face-to-face onboarding mode other than OTP e-KYC.
    2. First transaction is not a credit, or is a credit from an account not in the customer's own name.
    3. Debits allowed before the address positive confirmation date.
    4. PAN missing or not verified.
    5. Mobile used for OTP / alerts differs from the mobile at opening.
    6. Customer not categorised high risk before face-to-face / V-CIP verification.
    7. Where the bank has V-CIP, the remote onboarding journey does not offer it as the first option (43(1); demo).
- **Not complied if:** 1 or more cases in steps 2 to 6. Step 7 fails or finds 1 or more cases (sub-item check).
- **Observation:** In {n} accounts opened in non-face-to-face mode, the bank did not undertake the enhanced due diligence measures, viz., {measures_missed}, in contravention of paragraph 43 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-41 Politically exposed persons identified, approved by senior management and monitored

- **Paragraphs:** 44
- **Rule:** The bank must have a system to find out whether a customer or beneficial owner (or a family member or close associate) is a PEP. For a PEP it must establish the source of funds and wealth, get senior management approval to open the account (or to continue it when an existing customer becomes a PEP), and keep the account under enhanced ongoing monitoring.
- **Applies to:** All banks
- **Test type:** system, register, data
- **Period:** PEP customers on the reference date; approvals during the inspection period
- **Evidence and fields:**
    - REG-PEP (REG): cust_id, pep_type, identified_date, source_of_funds_record, approval_type, approved_by, approval_date, monitoring_level
    - DUMP-CUST (DUMP): cust_id, cust_name, pep_flag, pep_relative_flag, risk_category, onboarding_date
    - INFO-SYSTEM (INFO): system_name, module, parameter, value
- **Test:**
    1. A PEP identification method exists (screening against a PEP list or declaration plus checks).
    2. Exception: PEP (or family / associate) with no senior management approval, or approval dated after the account was opened.
    3. Exception: existing customer who became a PEP with no approval to continue.
    4. Exception: no source of funds / wealth record.
    5. Exception: PEP not under enhanced monitoring (no high-risk tag or no specific alert scenario).
- **Not complied if:** No identification system, or 1 or more exceptions.
- **Observation:** In {n} accounts of Politically Exposed Persons / their family members / close associates, the bank {defect} (senior management approval not obtained in {m} cases), in contravention of paragraph 44 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-42 Client accounts opened by professional intermediaries

- **Paragraphs:** 45(1), 45(2), 45(3), 45(4)
- **Rule:** When a professional intermediary opens a client account for a single client, the client must be identified. Pooled accounts are allowed for funds such as mutual and pension funds. The bank must not open accounts of intermediaries bound by confidentiality that bars disclosing clients to the bank, and must identify the beneficial owners of sub-accounts or co-mingled funds.
- **Applies to:** Banks with accounts opened by professional intermediaries
- **Test type:** register
- **Period:** Accounts open on the reference date
- **Evidence and fields:**
    - REG-RELIANCE (REG): cust_id, third_party_name, account_type, sub_account_bo_identified
    - DUMP-ACCT (DUMP): account_no, cust_id, holder_role, product_code
- **Test:**
    1. Population: intermediary-held client or pooled accounts.
    2. Exception: single-client account with the client not identified.
    3. Exception: intermediary that will not disclose its clients.
    4. Exception: sub-account or co-mingled funds with beneficial owners not identified.
- **Not complied if:** 1 or more exceptions.
- **Observation:** The bank had not identified the clients / beneficial owners in {n} accounts opened by professional intermediaries, in contravention of paragraph 45 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-43 Self Help Group accounts opened with CDD of all office bearers

- **Paragraphs:** 46
- **Rule:** For a Self Help Group savings account, CDD of all office bearers is enough (CDD of every member is not needed at opening, and may be done at credit linking).
- **Applies to:** Banks with SHG accounts
- **Test type:** data
- **Period:** SHG accounts open on the reference date
- **Evidence and fields:**
    - DUMP-ACCT (DUMP): account_no, cust_id, holder_role, product_code, open_date
    - DUMP-CUST (DUMP): cust_id, cust_type, kyc_status
- **Test:**
    1. Population: SHG accounts.
    2. Exception: office bearers not linked, or any linked office bearer without complete CDD.
- **Not complied if:** 1 or more exceptions.
- **Observation:** The bank had not carried out the CDD of office bearers in {n} accounts of Self Help Groups, in contravention of paragraph 46 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-44 Foreign student NRO accounts opened and operated within conditions

- **Paragraphs:** 47
- **Rule:** A foreign student's NRO account may be opened on the passport (with visa and immigration endorsement), a photograph and the admission letter. A local address declaration must be obtained and verified within 30 days; until then inward remittances are capped at USD 1,000 and withdrawals at ₹50,000 in total. Pakistani nationals need prior RBI approval.
- **Applies to:** Banks with foreign student accounts
- **Test type:** data
- **Period:** Accounts opened during the inspection period
- **Evidence and fields:**
    - DUMP-ACCT (DUMP): account_no, cust_id, account_type, open_date
    - DUMP-CUST (DUMP): cust_id, nationality, address_current
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr, counterparty_country
    - LOG-KYCUPD (REG): cust_id, address_verified_date
    - INFO-FILES (INFO): cust_id, file_type, file_contents
- **Test:**
    1. Population: NRO accounts of foreign students.
    2. Exception: local address not declared and verified within 30 days.
    3. Exception: before verification, foreign remittances above USD 1,000 or withdrawals above ₹50,000.
    4. Exception: Pakistani national without prior RBI approval.
    5. Account opened without a passport with visa and immigration endorsement, a photograph, or the admission letter of the Indian institution (47(1); sample of files).
- **Not complied if:** 1 or more exceptions. Step 5 fails or finds 1 or more cases (sub-item check).
- **Observation:** In {n} NRO accounts of foreign students, the bank {defect}, in contravention of paragraph 47 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-45 Foreign Portfolio Investor accounts opened on the prescribed documents

- **Paragraphs:** 48
- **Rule:** FPI accounts under the Portfolio Investment Scheme may be opened on the documents in the table in paragraph 48 for the FPI's category, with an undertaking to produce exempted documents on demand.
- **Applies to:** Banks with FPI accounts (rare for UCBs; usually Not applicable)
- **Test type:** data
- **Period:** FPI accounts open on the reference date
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_type, constitution
    - INFO-FORMS (INFO): format_name, sample_copy
- **Test:**
    1. Population: FPI accounts. If none, Not applicable.
    2. Exception: a document mandatory for the FPI's category missing, or no undertaking for exempted documents.
- **Not complied if:** 1 or more exceptions.
- **Observation:** In {n} accounts of Foreign Portfolio Investors, the bank had not obtained {missing_documents}, in contravention of paragraph 48 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

### Chapter VII – Record Management; VIII – Reporting to FIU-IND; IX – International obligations

#### R-KYC-46 Transaction and identification records kept for five years and retrievable quickly

- **Paragraphs:** 49(1), 49(2), 49(3), 49(4), 49(5), 49(6), 49(7), 73(2)(ii)(b), 73(3)(iii), 76(2)
- **Rule:** The bank must keep records of all transactions for at least five years from the transaction date, and identification and address records (including updates, account files, correspondence and analysis) for at least five years after the relationship ends. Records must allow any transaction to be reconstructed (nature, amount and currency, date, parties), be kept in hard or soft form, and be retrievable quickly for competent authorities. This includes wire transfer information and third-party product sales.
- **Applies to:** All banks
- **Test type:** system, data
- **Period:** Sample retrieval drill on transactions up to 5 years old and on accounts closed up to 5 years ago (no full extract needed)
- **Evidence and fields:**
    - INFO-SYSTEM (INFO): system_name, module, parameter, value, demo_date
    - DUMP-ACCT (DUMP): account_no, cust_id, status, close_date
    - DUMP-CUST (DUMP): cust_id, ovd_type
    - DUMP-TXN (DUMP): txn_id, account_no, txn_date, amount, mode, counterparty_name, narration
    - COM-AUTH (COM): authority, subject, sent_date, acknowledgement
    - DUMP-WIRE (DUMP): msg_ref, bank_role, inward_msg_ref, txn_date
- **Test:**
    1. Retrieval drill: ask for a random sample of transactions from 5 years ago (including wire transfer messages and third-party product sales) and identification records of accounts closed 4 to 5 years ago, including account files and business correspondence; time the retrieval.
    2. Check the transaction record carries nature, amount, currency, date and both parties.
    3. Exception: any sampled record not produced, or produced without the four elements.
    4. Requests from competent authorities in the period answered late or not at all.
    5. Where the bank acted as intermediary and technical limits stopped cross-border information travelling with the domestic leg, no five-year record of all the information received (73(2)(ii)(b)).
- **Not complied if:** 1 or more exceptions in steps 3 and 4. Step 5 fails or finds 1 or more cases (sub-item check).
- **Observation:** The bank could not produce the {record_type} in respect of {n} out of {N} sample cases called for, indicating that records were not maintained / preserved as required under paragraph 49 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-47 Non-profit organisation customers registered on NITI Aayog DARPAN

- **Paragraphs:** 50, 4(1)(xiii)
- **Rule:** For every customer that is a non-profit organisation (charitable or religious trust or society, or section 8 company), the bank must ensure its details are on the DARPAN portal, register them itself if not, and keep the record for five years after the relationship ends or the account is closed, whichever is later.
- **Applies to:** Banks with NPO customers
- **Test type:** data
- **Period:** NPO customers with accounts open at any time in the last 5 years
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_type, constitution, npo_flag, darpan_id
    - DUMP-ACCT (DUMP): account_no, cust_id, status, close_date
- **Test:**
    1. Population: NPO customers (by flag, constitution trust / society / section 8, or name keywords such as trust, foundation, samiti, mandir, masjid, church, educational society; verify).
    2. Exception: no DARPAN ID on record.
    3. Closed NPO accounts: DARPAN registration records not kept for five years after the relationship ended or the account was closed (sample).
- **Not complied if:** 1 or more exceptions. Step 3 fails or finds 1 or more cases (sub-item check).
- **Observation:** The bank had not registered the details of {n} customers who are non-profit organisations on the DARPAN portal of NITI Aayog, in contravention of paragraph 50 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-48 Reports to FIU-IND filed fully and on time, kept confidential, and no account restricted only because of an STR

- **Paragraphs:** 51, 52, 53
- **Rule:** The bank must furnish to FIU-IND the information in Rule 3 of the PML Rules (cash transaction reports, suspicious transaction reports, counterfeit currency reports, non-profit organisation transaction reports and cross-border wire transfer reports) within the time limits in Rule 8, using the FIU-IND formats and utilities. Each day of delay is a separate violation. Reporting must be kept confidential, and the bank must not restrict operations in an account merely because an STR was filed.
- **Applies to:** All banks
- **Test type:** register, data
- **Period:** Inspection period, month by month
- **Comparison:** Count of CTRs and STRs per month against the same months last year
- **Evidence and fields:**
    - REG-FIU (REG): report_type, period_or_trigger_date, suspicion_concluded_date, due_date, filing_date, ack_no, accounts_covered, rectification_date, validation_status
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr, mode, counterparty_country
    - DUMP-ACCT (DUMP): account_no, debit_hold_flag, freeze_flag, operation_ceased_flag
    - REG-ALERT (REG): alert_id, closed_date, disposition, str_ref
    - AUD (AUD): report_type, kyc_findings
- **Test:**
    1. For each month, check a CTR was filed and record the days of delay against the Rule 8 time limit.
    2. Re-perform CTR coverage: aggregate cash transactions per account per month against the Rule 3 threshold and find accounts missing from the CTR filed.
    3. STRs: days from the date of concluding suspicion (alert disposition) to filing, against the Rule 8 limit.
    4. NTR and CCR filed where the bank had NPO transactions or counterfeit notes.
    5. Accounts restricted (hold, freeze, ceased) where the only reason on record is an STR.
    6. Reports rejected by FIU-IND validation and not rectified, or rectified late (each day of delay counts); reports not in FIU-IND formats; for any non-computerised branch, no Principal Officer arrangement to feed its data into the electronic utility (52, 53).
    7. Instances where the fact of a CTR / STR or of record maintenance was disclosed to the customer or a third party, from complaints, vigilance and audit records (53, confidentiality).
- **Not complied if:** Any late or missing report, any account omitted from a CTR, or any account restricted only because of an STR. Any of steps 6 to 7 fails or finds 1 or more cases (sub-item checks).
- **Observation (delay):** The bank delayed the filing of {n} {report_type}(s) with FIU-IND by {d1} to {d2} days during {period}, each day of delay constituting a separate violation, in contravention of paragraphs 51 and 53 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (omission):** The bank did not report {n} cash transactions aggregating ₹{amount} in its Cash Transaction Reports to FIU-IND for {months}, in contravention of paragraph 51 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (restriction):** The bank restricted operations in {n} accounts merely on the basis of the STRs filed, in contravention of paragraph 53 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-49 Customers and transactions screened against sanctions and designated lists, with lists checked daily

- **Paragraphs:** 16(9), 55(1), 55(2), 56(2), 56(3), 56(6), 57, 58, 73(3)(ii)
- **Rule:** The bank must not hold any account of a person or entity on the UNSC 1267 / 1989 / 2253 and 1988 lists, the Schedules to the 2007 Order, the UAPA First and Fourth Schedules, the WMD designated list or the UNSCR 1718 list. It must check these lists daily for changes, screen every customer at onboarding and periodically against the current lists, refuse transactions of designated persons, and not process cross-border transactions of designated persons.
- **Applies to:** All banks
- **Test type:** system, register, data
- **Period:** Inspection period, day by day
- **Evidence and fields:**
    - REG-SCREEN (REG): list_name, list_version_date, list_downloaded_date, run_date, run_type, customers_screened, hits, hit_cust_id, disposition, disposed_by
    - DUMP-CUST (DUMP): cust_id, cust_name, date_of_birth, nationality, onboarding_date, sanctions_screened_date
    - DUMP-WIRE (DUMP): msg_ref, direction, domestic_or_cross_border, txn_date, originator_name, beneficiary_name
    - INFO-SYSTEM (INFO): system_name, module, parameter, value, demo_date
    - DUMP-TXN (DUMP): counterparty_name, txn_date, amount
- **Test:**
    1. Screening tool covers every list named in paragraphs 55 to 58 (list the ones missing).
    2. Days in the period with no list check; changes to a list taken into account more than one day late.
    3. Customers onboarded with no screening on or before the onboarding date.
    4. Customers not re-screened after a list update.
    5. Re-run: screen the full customer master and the cross-border wire originators / beneficiaries against current lists; any unresolved match is reported at once.
    6. Transactions put through for a customer or counterparty whose particulars match the designated lists (56(2)).
- **Not complied if:** Any list missing, any day without a check, 1 or more cases in steps 3 and 4, or any true match in step 5. Step 6 fails or finds 1 or more cases (sub-item check).
- **Observation (coverage):** The sanctions screening mechanism of the bank did not cover {lists_missing}, in contravention of paragraph(s) {paras_breached} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (not daily):** The bank did not verify the sanctions lists on a daily basis; no verification was carried out on {n} days during {period}, in contravention of paragraphs 55(2) and 57 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.
- **Observation (not screened):** {n} customers onboarded during {period} were not screened against the sanctions lists before the establishment of the relationship, in contravention of paragraphs 16(9) and 56(3) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-50 Matches reported and freeze / unfreeze orders under UAPA and WMD Act carried out without delay

- **Paragraphs:** 55(3), 55(4), 56(1), 56(4), 56(5), 56(7), 56(8), 56(9)
- **Rule:** Accounts resembling listed persons must be reported to FIU-IND and the Ministry of Home Affairs. Freezing under section 51A of UAPA must follow the Order of 2 February 2021. A WMD-list match must be reported at once to the Central Nodal Officer (Director, FIU-IND) with copies to the State Nodal Officer and RBI; the person must be stopped from transacting where there is reason to believe beyond doubt; freeze orders must be carried out without delay; and unfreezing applications must be sent to the CNO within two working days.
- **Applies to:** All banks (tested on cases in the period; Not applicable if there were no matches or orders)
- **Test type:** register
- **Period:** Inspection period
- **Evidence and fields:**
    - REG-SCREEN (REG): hit_cust_id, disposition, reported_to, reported_date, run_date
    - REG-FREEZE (REG): order_ref, order_date, authority, cust_id, account_no, action_taken, action_date, unfreeze_application_date, forwarded_to_cno_date, trigger_type
    - COM-AUTH (COM): authority, subject, sent_date, reference_no
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr
- **Test:**
    1. True or probable matches: reported to FIU-IND and MHA (UAPA) or the CNO, SNO and RBI (WMD); days taken.
    2. Freeze orders: action date against order date; any debit after the order date.
    3. Unfreeze applications: forwarded to the CNO within 2 working days.
    4. Cases where the bank had reason to believe that funds fall under section 12A(2) of the WMD Act and did not stop the customer from transacting, or did not inform the CNO by email, fax and post (56(7)).
- **Not complied if:** Any match not reported, any delay, or any debit after a freeze order. Step 4 fails or finds 1 or more cases (sub-item check).
- **Observation:** The bank {defect} in respect of {n} accounts resembling individuals / entities in the designated lists, in contravention of paragraph(s) {paras_breached} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-51 Enhanced due diligence for persons from FATF-listed jurisdictions, and countermeasures applied

- **Paragraphs:** 59, 60
- **Rule:** Using FATF statements circulated by RBI and public information, the bank must identify customers and transactions linked to jurisdictions that do not or insufficiently apply FATF Recommendations, apply proportionate EDD, examine the background and purpose of such transactions, keep written findings for RBI and other authorities, and apply countermeasures when called upon.
- **Applies to:** All banks
- **Test type:** data, register
- **Period:** Inspection period; FATF lists current at each transaction date
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, nationality, residence_country, risk_category
    - DUMP-TXN (DUMP): account_no, txn_date, amount, counterparty_country, mode
    - DUMP-WIRE (DUMP): msg_ref, domestic_or_cross_border, txn_date, amount, originator_name, beneficiary_name
    - COM-AUTH (COM): authority, subject, sent_date
    - POL-OTHER (POL): policy_name, policy_text
- **Test:**
    1. Customers whose nationality or residence is a FATF-listed jurisdiction, and transactions with such jurisdictions.
    2. Exception: customer not high risk or no EDD record.
    3. Exception: transaction with no written examination of background and purpose.
    4. Countermeasures called for by FATF or another body India belongs to and circulated by the Government or RBI in the period: each one applied (59).
- **Not complied if:** 1 or more exceptions. Step 4 fails or finds 1 or more cases (sub-item check).
- **Observation:** The bank did not apply enhanced due diligence / examine the background and purpose of {n} transactions aggregating ₹{amount} with persons from jurisdictions included in FATF statements, in contravention of paragraph 60 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

### Chapter X – Other Instructions

#### R-KYC-52 Customer information kept secret and not used for cross-selling without consent

- **Paragraphs:** 62
- **Rule:** The bank must keep customer information secret and must not use or share information collected at account opening for cross-selling or any other purpose without the customer's express permission. It may disclose only under compulsion of law, a duty to the public, the bank's own interest, or with the customer's consent, and must check that requests from agencies do not breach secrecy laws.
- **Applies to:** All banks
- **Test type:** register, process
- **Period:** Inspection period
- **Evidence and fields:**
    - REG-DISCLOSE (REG): request_date, requesting_agency, legal_basis, information_given, approved_by
    - AGR (AGR): counterparty, agreement_type, obligation_clauses
    - INFO-FORMS (INFO): format_name, sample_copy
- **Test:**
    1. Disclosures to agencies with no recorded legal basis among the four exceptions.
    2. Customer data shared with insurance, mutual fund or other tie-up partners for cross-selling without a consent clause signed by the customer.
- **Not complied if:** 1 or more cases.
- **Observation:** The bank shared customer information with {party} for {purpose} without the express permission of the customers in {n} cases, in contravention of paragraph 62 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-53 Foreign contributions received only as the FCRA permits

- **Paragraphs:** 63
- **Rule:** The bank must follow the Foreign Contribution (Regulation) Act, 2010, its Rules and RBI / MHA instructions, so that foreign contributions are credited only to accounts permitted under FCRA.
- **Applies to:** Banks whose customers receive foreign inward remittances
- **Test type:** data
- **Period:** Inspection period
- **Evidence and fields:**
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr, counterparty_country, narration, mode
    - DUMP-CUST (DUMP): cust_id, cust_type, constitution, npo_flag
    - COM-AUTH (COM): authority, subject, sent_date
- **Test:**
    1. Inward foreign remittances to NPOs, associations and other entities covered by FCRA.
    2. Exception: credit to an account that is not the FCRA account permitted for that entity, or to an entity with no FCRA registration / prior permission on record.
    3. Check MHA / RBI instructions in the period (e.g. lists of entities whose registration was cancelled) were acted on.
- **Not complied if:** 1 or more exceptions.
- **Observation:** The bank credited foreign contributions aggregating ₹{amount} to {n} accounts in violation of the provisions of the Foreign Contribution (Regulation) Act, 2010, in contravention of paragraph 63 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-54 KYC records uploaded to CKYCR on time and the KYC Identifier used and shared

- **Paragraphs:** 64(2), 64(4), 64(5), 64(6), 64(7), 64(8), 64(10)
- **Rule:** The bank must upload a customer's KYC records to CKYCR within 10 days of starting the relationship, using the CERSAI templates, for all individual accounts opened from 1 April 2017 and legal entity accounts from 1 April 2021. It must tell the customer the KYC Identifier once generated. Older accounts must be uploaded at periodic updation or earlier, and updated information must be sent to CKYCR within seven days. When CKYCR reports an update, the bank must retrieve it and update its own record. When a customer gives a KYC Identifier, the bank must download the record and must not ask for the same documents again unless one of the four exceptions in 64(10) applies.
- **Applies to:** All banks
- **Test type:** data
- **Period:** Inspection period
- **Comparison:** Share of customers with a KYC Identifier now against the previous inspection
- **Evidence and fields:**
    - LOG-CKYC (REG): cust_id, cust_type, relationship_start_date, upload_date, upload_type, ckyc_identifier, identifier_generated_date, identifier_communicated_date, update_obtained_date, update_uploaded_date, ckycr_update_alert_date, record_retrieved_date, rejection_reason
    - DUMP-CUST (DUMP): cust_id, cust_type, onboarding_date, ckyc_identifier, last_kyc_update_date
    - LOG-KYCUPD (REG): cust_id, updation_date, documents_obtained, ckyc_updated_date
- **Test:**
    1. New relationships in the period: not uploaded, or uploaded more than 10 days after the start (count days of delay); rejected uploads not corrected.
    2. KYC Identifier generated but not communicated to the customer.
    3. Legacy customers updated in the period but not uploaded / updated in CKYCR.
    4. Updated information uploaded more than 7 days after it was obtained.
    5. CKYCR update alerts not retrieved and applied to the bank's record.
    6. Customers onboarded with a KYC Identifier from whom the bank still took the same documents, with no 64(10) reason recorded.
- **Not complied if:** 1 or more cases in steps 1 to 6.
- **Observation:** The bank had not uploaded the KYC records of {n} customers (out of {N} relationships commenced during {period}) onto CKYCR within 10 days of commencement of the account-based relationship, and of {m} customers whose KYC was updated, in contravention of paragraph 64 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-55 FATCA / CRS registration, reporting and monitoring

- **Paragraphs:** 65
- **Rule:** If the bank is a Reporting Financial Institution under Income Tax Rule 114F, it must register on the Income Tax portal, file Form 61B (or a nil report) with the Designated Director's digital signature, have an IT framework and its audit for due diligence under Rule 114H, and constitute a High-Level Monitoring Committee under the Designated Director.
- **Applies to:** Banks that are Reporting Financial Institutions
- **Test type:** register
- **Period:** Last 2 reporting years
- **Evidence and fields:**
    - REG-FATCA (REG): registration_no, reporting_year, filing_date, signed_by, committee_meeting_dates
    - AUD (AUD): report_type, date, kyc_findings
    - POL-OTHER (POL): policy_name, policy_text
- **Test:**
    1. Registration as a Reporting Financial Institution (or a recorded decision that the bank is not one).
    2. Form 61B or nil report for each year, signed by the Designated Director.
    3. IT framework, its audit, and the High-Level Monitoring Committee with meetings.
    4. Due diligence and account closures follow the current CBDT guidance note and the Rule 114H(8) press release on closure of financial accounts (sample of reportable accounts) (65(6)).
- **Not complied if:** Any of steps 1 to 3 missing. Step 4 fails or finds 1 or more cases (sub-item check).
- **Observation:** The bank {defect} under the FATCA / CRS reporting framework, in contravention of paragraph 65 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-56 No payment of cheques or drafts presented after three months

- **Paragraphs:** 66
- **Rule:** The bank must not pay a cheque, draft, pay order or banker's cheque presented more than three months after its date.
- **Applies to:** All banks
- **Test type:** data
- **Period:** Inspection period
- **Evidence and fields:**
    - DUMP-CLG (DUMP): instrument_no, instrument_date, presented_date, amount, paid_or_collected
    - DUMP-REMIT (DUMP): instrument_type, instrument_no, issue_date, paid_date, amount
- **Test:**
    1. Exception: paid instruments where presented_date (or paid_date) is more than three months after instrument_date.
- **Not complied if:** 1 or more exceptions.
- **Observation:** The bank made payment of {n} instruments aggregating ₹{amount} presented beyond three months from the date of the instruments, in contravention of paragraph 66 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-57 Highly suspicious transactions and accounts identified by objective parameters, with debit holds properly approved

- **Paragraphs:** 67(1), 67(2), 4(2)(via), 4(2)(viia), 4(2)(viib), 4(2)(ixa)
- **Rule:** The bank must have technological or other solutions that identify highly suspicious transactions and accounts (including money mule accounts) on objective parameters while limiting false positives. A debit hold may be placed only on a high degree of suspicion that the transaction or account relates to a scheduled offence, financial fraud or terrorist financing, with approval at an appropriately higher level, and never mechanically at account level.
- **Applies to:** All banks
- **Test type:** system, policy, register
- **Period:** Since 27 November 2026 (date of insertion), up to the reference date
- **Evidence and fields:**
    - INFO-SYSTEM (INFO): system_name, module, parameter, value, demo_date
    - POL-OTHER (POL): policy_name, policy_text, approval_date
    - REG-DEBITHOLD (REG): account_no, hold_type, hold_date, basis, approved_by, approver_level, hold_amount
- **Test:**
    1. Solution exists, with written objective parameters (for example the mule indicators in scenario S-KYC-03).
    2. Each debit hold has a recorded basis of high suspicion and approval at the level the policy sets.
    3. Exception: account-level holds placed where only a transaction amount was suspicious, or holds placed in bulk on one day for many accounts without individual assessment.
- **Not complied if:** No solution or parameters, or 1 or more exceptions.
- **Observation:** The bank {defect} for identification of highly suspicious transactions / accounts, in contravention of paragraph 67 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025, as amended by the Second Amendment Directions, 2026 dated November 27, 2026.

#### R-KYC-58 Debit hold procedure followed within the prescribed timelines, with records kept

- **Paragraphs:** 67(3), 67(4), 67(5), 67(6), 67(7), 67(8), 49(1A), 4(2)(viiia), 4(2)(ixb)
- **Rule:** After a debit hold the bank must notify the customer promptly (digital) or by end of the next working day, giving reasons, the removal process, contact details and seven days to explain. It must decide within seven days of receiving an explanation (remove the hold, or continue it and report to the jurisdictional police authority with reasons); without an explanation in seven days it must continue the hold and report. It must notify every decision, do EDD after reporting, follow any direction of a competent authority, and, with no direction in 30 days of reporting, remove the hold on the 31st day if satisfied with the EDD. All hold details must be kept for five years.
- **Applies to:** All banks that placed debit holds
- **Test type:** register
- **Period:** Holds placed since 27 November 2026
- **Evidence and fields:**
    - REG-DEBITHOLD (REG): account_no, cust_id, hold_amount, hold_date, customer_notified_date, notice_channel, explanation_due_date, explanation_received_date, decision, decision_date, decision_notified_date, police_reported_date, police_station, edd_done_date, authority_direction_date, release_date, release_notified_date, direction_complied_date, direction_notified_date
    - DUMP-CUST (DUMP): cust_id, mobile_no, email
- **Test:**
    1. Notice to customer later than the next working day (or later than same day where digital contact exists), or notice missing reasons / process / contact / 7-day window.
    2. Decision more than 7 days after the explanation was received.
    3. No explanation in 7 days, but hold removed or not reported to police.
    4. Decision not notified to the customer.
    5. Reported to police but no EDD.
    6. No direction within 30 days of reporting, and hold neither removed on day 31 nor continued with an unsatisfactory EDD record.
    7. Any field required by 49(1A) missing from the register.
    8. Directions from the police, a court or another competent authority received during the hold: not complied with, or the account holder not told within the time allowed (67(7)).
- **Not complied if:** 1 or more cases in steps 1 to 7. Step 8 fails or finds 1 or more cases (sub-item check).
- **Observation:** In {n} cases of debit hold placed during {period}, the bank {defect} (for instance, the account holder was not notified within the stipulated time in {m} cases), in contravention of paragraph(s) {paras_breached} of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025, as amended by the Second Amendment Directions, 2026 dated November 27, 2026.

#### R-KYC-59 Grievance redressal for debit hold actions

- **Paragraphs:** 67(9)
- **Rule:** The bank must designate Nodal Officers for complaints arising from debit hold actions, display their name, number, address and email on its website and in all branches, acknowledge each complaint on receipt, resolve it within 30 calendar days, and keep an MIS to track complaints.
- **Applies to:** All banks
- **Test type:** register, process
- **Period:** Since 27 November 2026
- **Evidence and fields:**
    - REG-GRIEV (REG): complaint_id, received_date, acknowledged_date, resolved_date, outcome, nodal_officer
    - INFO-FORMS (INFO): format_name, sample_copy
- **Test:**
    1. Nodal Officers designated; details on the website and at branches (sample branches).
    2. MIS exists.
    3. Complaints not acknowledged on receipt, or resolved after 30 days.
- **Not complied if:** Step 1 or 2 fails, or 1 or more cases in step 3.
- **Observation:** The bank {defect} for redressal of complaints arising out of debit holds, in contravention of paragraph 67(9) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025, as amended by the Second Amendment Directions, 2026 dated November 27, 2026.

#### R-KYC-60 Account payee cheques collected only for the payee

- **Paragraphs:** 68
- **Rule:** The bank must collect an account payee cheque only into the account of the payee. The only exception is cheques up to ₹50,000 for its customers that are co-operative credit societies, where the payee is a member of that society.
- **Applies to:** All banks
- **Test type:** data
- **Period:** Inspection period
- **Evidence and fields:**
    - DUMP-CLG (DUMP): instrument_no, amount, payee_name, credited_account, credited_account_name, account_payee_flag, paid_or_collected
    - DUMP-CUST (DUMP): cust_id, cust_type, constitution
- **Test:**
    1. Population: account payee cheques collected.
    2. Exception: payee name does not match the credited account name (fuzzy match, then verify), unless the credited account is a co-operative credit society and the amount is ₹50,000 or less.
- **Not complied if:** 1 or more exceptions.
- **Observation:** The bank collected {n} account payee cheques aggregating ₹{amount} for persons other than the payee constituent, in contravention of paragraph 68 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-61 Correspondent banking relationships approved and checked as required

- **Paragraphs:** 72, 5(3)(v)(b)
- **Rule:** The bank must have a policy approved by the Board or a committee headed by the Chairman / CEO / MD for cross-border correspondent relationships. Each relationship needs information on the respondent's business, reputation, supervision and AML / CFT controls, prior senior management approval and post facto Board or committee approval, documented responsibilities, CDD access for payable-through accounts, and no shell banks.
- **Applies to:** Banks with correspondent banking relationships (usually Not applicable to UCBs)
- **Test type:** policy, register
- **Period:** Relationships existing on the reference date
- **Evidence and fields:**
    - POL-OTHER (POL): policy_name, policy_text, approval_authority, approval_date
    - REG-CORR (REG): respondent_bank, country, start_date, due_diligence_record, senior_mgmt_approval_date, board_post_facto_date, shell_bank_check, aml_controls_assessment, payable_through_flag, aml_responsibilities_documented, shell_bank_use_confirmation, respondent_kyc_policy_obtained
- **Test:**
    1. Policy exists and approved at the right level.
    2. Exception: relationship without due diligence record, senior management approval before start, or post facto Board approval.
    3. Exception: shell bank relationship, or respondent in a FATF-listed jurisdiction without extra caution recorded.
    4. Due diligence file of a respondent lacks an element of 72(1) and (2): nature of business, reputation, quality of supervision, past ML / TF investigations or action, management, major business, purpose of the account, third parties that will use it, AML / CFT controls.
    5. AML / CFT responsibilities of each institution not documented (72(4)).
    6. Payable-through accounts: no evidence that the respondent does CDD and ongoing due diligence on customers with direct access, and can give CDD information immediately on request (72(5), 72(6)).
    7. No confirmation that the respondent does not let shell banks use its accounts; respondent's KYC / AML policies and EDD for transactions through the correspondent account not obtained (72(8), 72(10)).
- **Not complied if:** No policy, or 1 or more exceptions. Any of steps 4 to 7 fails or finds 1 or more cases (sub-item checks).
- **Observation:** The bank {defect} in respect of {n} correspondent banking relationships, in contravention of paragraph 72 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-62 Wire transfers carry complete originator and beneficiary information

- **Paragraphs:** 73(1), 73(2)(i)(a), 73(2)(i)(c), 73(2)(ii)(a), 73(2)(ii)(c), 73(2)(ii)(d), 73(2)(iii), 73(2)(iv), 73(3)(i)
- **Rule:** Cross-border wire transfers, domestic wire transfers by account holders, and domestic wire transfers of ₹50,000 and above by non-account holders must carry the originator's name, account number (or unique reference), address or ID number or date and place of birth, and the beneficiary's name and account number. The ordering bank must not execute a transfer that lacks this. Intermediary and beneficiary banks must detect transfers missing information and have risk-based policies on what to do. Where unregulated entities are involved, agreements must carry the wire transfer obligations and a termination clause.
- **Applies to:** All banks that send or receive wire transfers
- **Test type:** data, policy
- **Period:** Inspection period
- **Evidence and fields:**
    - DUMP-WIRE (DUMP): msg_ref, utr, direction, domestic_or_cross_border, txn_date, amount, originator_name, originator_account, originator_address_or_id, beneficiary_name, beneficiary_account, status, bank_role, batch_ref, inward_msg_ref, info_request_date, info_requested_by, info_provided_date
    - POL-OTHER (POL): policy_name, policy_text
    - AGR (AGR): counterparty, agreement_type, obligation_clauses, termination_clause, last_review_date
    - REG-FIU (REG): report_type, filing_date
- **Test:**
    1. Outward messages in scope with any required field blank or a placeholder (e.g. "NA", "CASH", branch name as originator).
    2. Inward messages lacking information that were credited with no follow-up record.
    3. Policy on executing, rejecting or suspending deficient transfers exists.
    4. Agreements with unregulated entities in the wire transfer chain lack the obligation or termination clause.
    5. Batch transfers: an individual transfer without the originator's account number or unique reference, or a batch file without full originator and beneficiary information (73(1)(ii)).
    6. Information requests from an intermediary or beneficiary bank or an authority answered more than 3 working days later; requests from law enforcement or FIU-IND not answered immediately (73(1)(iv), 73(1)(v)).
    7. As intermediary bank: originator or beneficiary information dropped from the onward message (compare inward and onward messages) (73(2)(ii)(a)).
    8. Where the bank controls both the ordering and beneficiary side (for example as an MTSS agent), STR decisions do not use the information from both sides, or a suspicious transfer was not reported (73(2)(iv)).
- **Not complied if:** 1 or more cases in steps 1, 2 or 4, or no policy in step 3. Any of steps 5 to 8 fails or finds 1 or more cases (sub-item checks).
- **Observation:** {n} wire transfers aggregating ₹{amount} effected by the bank during {period} did not contain the required originator / beneficiary information, in contravention of paragraph 73 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-63 Remittances and products of ₹50,000 and above only by debit to account or cheque, with PAN, and purchaser named on drafts

- **Paragraphs:** 74, 76(4), 76(5)
- **Rule:** Demand drafts, mail / telegraphic transfers, NEFT, IMPS and other remittances, travellers' cheques, and sales of own or third-party products, card dues and prepaid card loads of ₹50,000 and above must be paid for by debit to the customer's account or by cheque, not cash, and PAN must be obtained and verified for such product sales. Demand drafts, pay orders and banker's cheques must carry the purchaser's name on the face.
- **Applies to:** All banks
- **Test type:** data
- **Period:** Inspection period
- **Evidence and fields:**
    - DUMP-REMIT (DUMP): instrument_type, instrument_no, issue_date, amount, purchaser_name, purchaser_account, purchaser_pan, payment_mode, walk_in_flag
    - REG-TPP (REG): sale_date, product, amount, payment_mode, pan, pan_verified_flag
- **Test:**
    1. Remittances and instruments of ₹50,000 and above paid in cash.
    2. Product sales of ₹50,000 and above paid in cash, or without PAN obtained and verified.
    3. DDs / pay orders / banker's cheques with no purchaser name.
- **Not complied if:** 1 or more cases.
- **Observation:** The bank issued {n} demand drafts / remittances of ₹50,000 and above aggregating ₹{amount} against cash payment, in contravention of paragraph 74(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-64 Third-party product sales monitored by AML software

- **Paragraphs:** 76(3)
- **Rule:** When selling third-party products as agent, the bank must have AML software that captures, generates and analyses alerts on these transactions, including walk-in customers, for CTR and STR filing.
- **Applies to:** Banks selling third-party products
- **Test type:** system
- **Period:** Inspection period
- **Evidence and fields:**
    - INFO-SYSTEM (INFO): system_name, module, parameter, value
    - REG-ALERT (REG): alert_id, scenario, generated_date
- **Test:**
    1. AML software covers third-party product transactions (demo); alerts generated on them in the period.
- **Not complied if:** No such coverage.
- **Observation:** The AML software of the bank did not capture transactions relating to sale of third-party products for the purpose of filing CTR / STR, in contravention of paragraph 76(3) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### R-KYC-65 'At par' cheque facility used only as permitted and monitored

- **Paragraphs:** 77
- **Rule:** The bank may use the 'at par' cheque facility of a commercial bank only for its own use, for KYC-compliant account holders (with ₹50,000 and above strictly by debit to account), and for walk-in customers against cash below ₹50,000 per person. It must keep records of each cheque (applicant, account, beneficiary, date), keep enough balance with the commercial bank, cross every cheque 'account payee', and review the arrangement for risks.
- **Applies to:** Banks using an 'at par' cheque facility
- **Test type:** data, register
- **Period:** Inspection period
- **Evidence and fields:**
    - REG-ATPAR (REG): cheque_no, issue_date, amount, applicant_name, applicant_account, beneficiary, payment_mode, crossed_account_payee, walk_in_flag, dishonoured_flag
    - DUMP-CUST (DUMP): cust_id, kyc_status
    - AGR (AGR): counterparty, agreement_type, last_review_date, obligation_clauses
    - MIN-BOARD (MIN): meeting_date, agenda_item
- **Test:**
    1. Cheques of ₹50,000 and above not by debit to account; walk-in cheques against cash of ₹50,000 and above.
    2. Cheques issued for account holders whose KYC is not complete.
    3. Cheques not crossed account payee; register fields missing.
    4. No review of the arrangement in the period.
    5. Arrangement for sub-member co-operative banks or societies using the facility does not keep the right to verify their KYC / AML records (77(2)).
    6. At-par cheques dishonoured for want of balance or drawing arrangement with the commercial bank (77(3)(ii)(b)).
- **Not complied if:** 1 or more cases, or no review. Any of steps 5 to 6 fails or finds 1 or more cases (sub-item checks).
- **Observation:** The bank issued {n} 'at par' cheques in violation of the prescribed conditions ({defect}), in contravention of paragraph 77 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

## Scenario-based rules

#### S-KYC-01 Overdue KYC by risk category, with the notice trail before and after the due date

- **Combines:** R-KYC-35, R-KYC-38, R-KYC-36 · **Paragraphs:** 41(1), 41(2), 41(7), 41(5)(iii)
- **Question:** For customers whose KYC fell due, did the bank update KYC in time for each risk category, and if not, did it at least send three advance intimations (one by letter) before the due date and three reminders (one by letter) after it, recorded against each customer? Where KYC was updated, was the customer told the date?
- **Period:** Customers with a due date from 1 January 2026 to the reference date
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_type, risk_category, last_kyc_update_date, mobile_no, address_current
    - DUMP-ACCT (DUMP): account_no, cust_id, open_date, status, balance
    - REG-NOTICE (REG): cust_id, notice_kind, channel, sent_date, kyc_due_date, delivery_status, letter_dispatch_ref
    - LOG-KYCUPD (REG): cust_id, updation_date, intimation_sent_date
- **Steps:**
    1. Compute each customer's due date (2 / 8 / 10 years from opening or last updation; 41(2) relief for low-risk individuals).
    2. Leg A, overdue: not updated by the reference date. Split by H / M / L, with balances.
    3. Leg B, advance notices: for every customer in the population (updated or not), count notices sent before the due date; fewer than 3, or no letter, is a failure.
    4. Leg C, reminders: for customers still not updated after the due date, count reminders after it; fewer than 3, or no letter, is a failure.
    5. Leg D, timing: notices sent only after the due date (no advance notice at all) are reported separately.
    6. Leg E, intimation: customers updated in the period with no intimation of the updation date.
    7. Present a table: risk category x (overdue, no advance notice, no reminder, notice only after due date, no intimation).
- **Not complied if:** Any case in legs A to E.
- **Observation:** The bank had not carried out periodic updation of KYC in respect of {n_H} high-risk, {n_M} medium-risk and {n_L} low-risk customers within the mandated periodicity of two, eight and ten years respectively, as on {date}, in contravention of paragraph 41(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025. Further, in respect of {n_adv} customers the bank had not given the requisite three advance intimations, including one by letter, prior to the due date, and in respect of {n_rem} customers it had not given three reminders after the due date, in contravention of paragraph 41(7) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-02 High-risk customers without the higher care the Direction expects

- **Combines:** R-KYC-18, R-KYC-19, R-KYC-35, R-KYC-33 · **Paragraphs:** 19(1), 40(1), 41(1), 38, 54
- **Question:** Are high-risk customers actually treated as high risk: is their KYC updated within two years, is their categorisation reviewed every six months, and does the monitoring system apply tighter scenarios to them?
- **Period:** Inspection period; as on the reference date for KYC status
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, risk_category, risk_category_date, risk_review_date, last_kyc_update_date, occupation_or_business
    - REG-ALERT (REG): alert_id, scenario, cust_id, generated_date, disposition
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr, mode
    - INFO-SYSTEM (INFO): system_name, module, parameter, value
- **Steps:**
    1. Population: customers categorised high risk.
    2. Leg A: KYC overdue (2-year rule).
    3. Leg B: risk review older than six months.
    4. Leg C: no alert ever generated in the period although the account had credits above the bank's own high-risk threshold (or any cash credits above ₹10 lakh in a month where the bank has no threshold, as an inspection default the inspector can change).
    5. Report customers failing two or more legs as priority cases.
- **Not complied if:** Any case in legs A to C.
- **Observation:** Of the {N} customers categorised by the bank as high risk, KYC was not updated within two years in {a} cases, the risk categorisation was not reviewed in the last six months in {b} cases, and {c} accounts were not subjected to enhanced monitoring despite {pattern}, in contravention of paragraphs 41(1), 40(1) and 38 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-03 Money mule indicators in accounts the bank did not flag

- **Combines:** R-KYC-33, R-KYC-57, R-KYC-48, R-KYC-18 · **Paragraphs:** 4(2)(ixa), 4(2)(viia), 38, 39(1), 39(3), 54, 67(1), 51
- **Question:** Do accounts show the pattern of money mule accounts (pass-through of funds from many unrelated senders, quickly withdrawn or moved out) while the bank's monitoring raised no alert, filed no STR and took no action under the highly suspicious account SOP?
- **Period:** Inspection period, with monthly turnover per account
- **Comparison:** Account turnover against the customer's declared annual income and against the account's own average in its first months
- **Evidence and fields:**
    - DUMP-ACCT (DUMP): account_no, cust_id, open_date, account_type, onboarding_mode, branch_code, balance, debit_hold_flag
    - DUMP-CUST (DUMP): cust_id, occupation_or_business, annual_income, risk_category, mobile_no, email, address_current, date_of_birth, staff_flag
    - DUMP-TXN (DUMP): txn_id, account_no, txn_date, txn_time, amount, dr_cr, mode, channel, counterparty_name, counterparty_account, counterparty_ifsc, narration
    - REG-MOBCHG (REG): cust_id, account_no, request_date, new_mobile
    - REG-ALERT (REG): alert_id, account_no, generated_date, disposition, str_ref
    - REG-FIU (REG): report_type, accounts_covered, filing_date
    - REG-DEBITHOLD (REG): account_no, hold_date
- **Steps:**
    Score each account on these indicators (each is a data test; the inspector sets the weights and cut-offs):
    1. Young account: opened in the last 6 months.
    2. Turnover mismatch: credits in the period exceed the declared annual income, or credit turnover is many times the average balance (39(3)).
    3. Pass-through: 80% or more of credits leave within 24 hours, leaving a low balance.
    4. Many senders: credits from a large number of distinct counterparties (UPI / IMPS), most of them small and round.
    5. Rapid cash-out: ATM / cash / transfer-out soon after credits, often from distant locations.
    6. Shared identifiers: mobile, email or address shared with other unrelated customers, or with staff.
    7. Mobile changed soon after opening.
    8. Profile: student, homemaker, labourer or no income declared, with high-value flows.
    Then for accounts above the inspector's cut-off:
    9. Leg A: no alert generated (monitoring failure, paragraphs 38, 39, 54).
    10. Leg B: alert generated but closed without STR or without rationale (paragraph 51).
    11. Leg C: not identified as highly suspicious / no debit hold decision under the SOP (paragraph 67(1)).
    12. Leg D: still categorised low risk.
    The output is a ranked case list; each case is a lead for validation, not yet a finding.
- **Not complied if:** Any validated case in legs A to D.
- **Observation:** Scrutiny of the transaction data revealed that {n} accounts (aggregate credits of ₹{amount} during {period}) exhibited characteristics of money mule accounts, viz., {indicators}. The bank's transaction monitoring system did not generate alerts in {a} of these accounts, STRs were not filed in {b} accounts, and the accounts were not identified as highly suspicious accounts, in contravention of paragraphs 38, 39, 51 and 54 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025 and paragraph 67(1) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025, as amended by the Second Amendment Directions, 2026 dated November 27, 2026.

#### S-KYC-04 Mobile numbers and contact details shared by unrelated customers or with staff

- **Combines:** R-KYC-24, R-KYC-09, R-KYC-07, R-KYC-40 · **Paragraphs:** 23(9), 16(1), 43(2), 5(3)(v)(a)
- **Question:** Is the same mobile number or email registered for many unrelated customers, or for a staff member, which suggests accounts opened or controlled by someone other than the account holder?
- **Period:** Reference date; mobile changes in the inspection period
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_name, mobile_no, email, address_current, staff_flag, onboarding_mode
    - LOG-DKYC (REG): caf_no, cust_id, officer_id, customer_otp_mobile, officer_mobile
    - REG-MOBCHG (REG): cust_id, new_mobile, effective_date, approved_by
    - REG-HR (REG): employee_id, role
- **Steps:**
    1. Group customers by mobile number and by email; keep groups with customers of different surnames and addresses (family members excluded where the same address and surname).
    2. Match customer mobile numbers against the staff mobile list.
    3. Leg A: digital KYC OTP sent to an officer's mobile (23(9)).
    4. Leg B: non-face-to-face accounts where the shared number was linked through a mobile change (43(2), 5(3)(v)(a)).
    5. Leg C: groups whose accounts also show the mule indicators of S-KYC-03.
- **Not complied if:** Any validated case in legs A to C, or groups in step 1 the bank cannot explain.
- **Observation:** The same mobile number / email ID was registered against {n} unrelated customers in {g} groups, and the mobile numbers of bank staff were registered in {m} customer accounts, raising concerns about the genuineness of the accounts and the effectiveness of the bank's CDD, in contravention of paragraphs 16(1) and 23(9) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-05 Non-face-to-face accounts that skipped one or more EDD safeguards

- **Combines:** R-KYC-40, R-KYC-13, R-KYC-18, R-KYC-07 · **Paragraphs:** 43(2), 43(3), 43(4), 43(5), 43(6)
- **Question:** For every account opened non-face-to-face, were all five safeguards met together: first credit from the customer's own KYC-complied account, address confirmed before operations, PAN verified, high-risk tag, and no alternate mobile?
- **Period:** Accounts opened during the inspection period
- **Evidence and fields:**
    - DUMP-ACCT (DUMP): account_no, cust_id, onboarding_mode, open_date
    - DUMP-CUST (DUMP): cust_id, cust_name, pan_verified_flag, risk_category, mobile_no
    - DUMP-TXN (DUMP): account_no, txn_date, txn_time, amount, dr_cr, counterparty_name, counterparty_account
    - LOG-KYCUPD (REG): cust_id, address_verified_date
    - REG-MOBCHG (REG): cust_id, effective_date
- **Steps:**
    1. Population: non-face-to-face accounts (other than OTP e-KYC).
    2. For each account, test the five safeguards and record which failed.
    3. Report counts per safeguard and the accounts failing two or more.
- **Not complied if:** Any account failing any safeguard.
- **Observation:** Of the {N} accounts opened in non-face-to-face mode during {period}, the first transaction was not a credit from the customer's KYC-complied account in {a} accounts, operations were allowed before positive confirmation of address in {b} accounts, PAN was not verified in {c} accounts and {d} customers were not categorised as high risk, in contravention of paragraph 43 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-06 OTP e-KYC accounts that crossed limits or the one-year window

- **Combines:** R-KYC-25, R-KYC-54 · **Paragraphs:** 24(3), 24(4), 24(5), 24(6), 24(7), 24(8), 24(9)
- **Question:** Did any Aadhaar OTP e-KYC account cross the balance, credit or loan limits, or run beyond one year without full CDD, and did the bank's alerts catch it? Were these accounts flagged as OTP e-KYC in CKYCR?
- **Period:** Last 2 financial years
- **Evidence and fields:**
    - DUMP-ACCT (DUMP): account_no, cust_id, account_type, onboarding_mode, open_date, status, balance, sanction_amount, operation_ceased_flag, close_date
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr
    - REG-ALERT (REG): alert_id, scenario, account_no, generated_date
    - LOG-CKYC (REG): cust_id, upload_date, nftf_otp_flag
- **Steps:**
    1. Leg A: limit breaches (balance above ₹1 lakh, credits above ₹2 lakh in a financial year, non-term or above-₹50,000 loans).
    2. Leg B: accounts past one year without full CDD that were not closed (deposit) or still debited (loan).
    3. Leg C: breaches with no alert generated.
    4. Leg D: CKYCR upload without the OTP e-KYC flag.
- **Not complied if:** Any case in legs A to D.
- **Observation:** In {n} accounts opened through Aadhaar OTP based e-KYC, the bank allowed {breaches}; its monitoring system did not generate alerts in {m} of these cases, in contravention of paragraphs 24(3) to 24(9) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-07 Small accounts that outgrew their limits and stayed open

- **Combines:** R-KYC-28, R-KYC-33 · **Paragraphs:** 27(1), 27(2), 27(3), 27(4)
- **Question:** Did small accounts receive more, hold more or pay out more than allowed, receive foreign remittances, or stay open beyond 12 / 24 months without full KYC, and were they converted or stopped?
- **Period:** Inspection period, monthly and by financial year
- **Evidence and fields:**
    - DUMP-ACCT (DUMP): account_no, cust_id, product_code, open_date, status, balance
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr, counterparty_country, narration
    - DUMP-CUST (DUMP): cust_id, kyc_status
- **Steps:**
    1. Leg A: limit breaches (credits, monthly withdrawals, balance).
    2. Leg B: foreign remittance credited.
    3. Leg C: still operational beyond the permitted period without full KYC.
    4. Leg D: after a breach, account neither converted to a regular account with full CDD nor restricted to permitted withdrawals.
- **Not complied if:** Any case in legs A to D.
- **Observation:** In {n} small accounts, the bank allowed transactions beyond the prescribed limits / operation beyond the permitted period and did not complete the CDD, in contravention of paragraph 27 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-08 PEPs without approval, high-risk tag or enhanced monitoring

- **Combines:** R-KYC-41, R-KYC-18, R-KYC-33 · **Paragraphs:** 44, 19(3), 38
- **Question:** Are there customers who are PEPs (or their family / close associates) by any available source, but who were not flagged, not approved by senior management, not high risk, or not monitored more closely?
- **Period:** Reference date
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_name, occupation_or_business, pep_flag, pep_relative_flag, risk_category
    - REG-PEP (REG): cust_id, approval_date, source_of_funds_record
    - REG-ALERT (REG): cust_id, scenario, generated_date
- **Steps:**
    1. Find likely PEPs: occupation text (MLA, MP, minister, corporator, sarpanch where the policy treats them as PEPs, senior officer, judge, PSU head), the bank's own PEP list, and directors of the bank where the policy covers them.
    2. Leg A: likely PEP not flagged.
    3. Leg B: flagged PEP without senior management approval or source of funds.
    4. Leg C: flagged PEP not high risk, or no PEP-specific monitoring.
- **Not complied if:** Any validated case in legs A to C.
- **Observation:** {n} accounts of Politically Exposed Persons / their family members were not identified as such, and in {m} PEP accounts senior management approval was not obtained / enhanced monitoring was not carried out, in contravention of paragraph 44 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-09 Debit hold cases traced from placement to release, against every timeline

- **Combines:** R-KYC-57, R-KYC-58, R-KYC-59 · **Paragraphs:** 67(2), 67(3), 67(4), 67(5), 67(6), 67(8), 67(9), 49(1A)
- **Question:** For each debit hold, were approval, customer notice, explanation window, decision, police report, EDD, 30-day wait and release all done in order and on time, and was any complaint handled within 30 days?
- **Period:** Holds placed since 27 November 2026
- **Evidence and fields:**
    - REG-DEBITHOLD (REG): account_no, hold_date, approved_by, approver_level, customer_notified_date, explanation_received_date, decision_date, decision_notified_date, police_reported_date, edd_done_date, authority_direction_date, release_date, release_notified_date
    - REG-GRIEV (REG): complaint_id, received_date, acknowledged_date, resolved_date
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr
- **Steps:**
    1. Build a timeline per hold and measure each interval against the SOP limit.
    2. Leg A: approval missing or at a lower level.
    3. Leg B: any interval breached (notice, decision, release on day 31).
    4. Leg C: debits allowed in held amount / account while the hold was on.
    5. Leg D: related complaints not resolved in 30 days.
- **Not complied if:** Any case in legs A to D.
- **Observation:** In {n} out of {N} cases of debit hold, the bank did not adhere to the timelines prescribed in the Standard Operating Procedure ({intervals_breached}), in contravention of paragraph 67 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025, as amended by the Second Amendment Directions, 2026 dated November 27, 2026.

#### S-KYC-10 Sanctions list change followed through to screening, reporting and freezing

- **Combines:** R-KYC-49, R-KYC-50 · **Paragraphs:** 55(2), 55(3), 55(4), 56(3), 56(4), 57
- **Question:** Each time a list changed, did the bank pick up the change within a day, re-screen its customers, dispose of the hits, report true matches and act on freeze orders without delay?
- **Period:** Inspection period
- **Evidence and fields:**
    - REG-SCREEN (REG): list_name, list_version_date, list_downloaded_date, run_date, hits, hit_cust_id, disposition, reported_to, reported_date
    - REG-FREEZE (REG): order_date, account_no, action_date
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr
- **Steps:**
    1. For every list update in the period: days to download, days to re-screen.
    2. Hits not disposed of, or disposed of without rationale.
    3. True matches not reported, or reported late.
    4. Debits after a freeze order date.
- **Not complied if:** Any delay or any case in steps 2 to 4.
- **Observation:** The bank took {d} days to take into account {k} modifications to the sanctions lists during {period} and did not report / act on {n} matches, in contravention of paragraphs 55 and 56 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-11 CKYCR lifecycle from account opening to periodic updation

- **Combines:** R-KYC-54, R-KYC-35, R-KYC-36 · **Paragraphs:** 64(2), 64(7), 64(8), 64(9), 64(10), 41(1)
- **Question:** For each customer, was the KYC uploaded within 10 days, the KYC Identifier shared, legacy records uploaded at updation, updates sent within 7 days, and was the customer not asked again for documents already in CKYCR?
- **Period:** Inspection period
- **Comparison:** Share of customers with a KYC Identifier against the previous inspection
- **Evidence and fields:**
    - LOG-CKYC (REG): cust_id, relationship_start_date, upload_date, ckyc_identifier, identifier_communicated_date, update_obtained_date, update_uploaded_date
    - DUMP-CUST (DUMP): cust_id, onboarding_date, ckyc_identifier, last_kyc_update_date
    - LOG-KYCUPD (REG): cust_id, updation_date, documents_obtained, ckyc_updated_date
- **Steps:**
    1. Leg A: new relationships uploaded late or not at all (days of delay distribution).
    2. Leg B: identifier not communicated.
    3. Leg C: legacy customers updated in the period but not uploaded.
    4. Leg D: updates not sent within 7 days.
    5. Leg E: documents collected again from customers onboarded with a KYC Identifier, without a 64(10) reason.
- **Not complied if:** Any case in legs A to E.
- **Observation:** The bank delayed / did not upload the KYC records of {a} new customers onto CKYCR within 10 days, did not upload the records of {b} existing customers at the time of periodic updation, and did not communicate the KYC Identifier to {c} customers, in contravention of paragraph 64 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-12 Cash transactions split to stay below ₹50,000

- **Combines:** R-KYC-21, R-KYC-63, R-KYC-11 · **Paragraphs:** 20(5), 20(6), 73(2)(i)(b), 74(1), 70
- **Question:** Do walk-in customers or account holders buy drafts, remittances or products in cash in amounts just under ₹50,000, on the same or consecutive days, so that together they cross ₹50,000 without identification or debit to account?
- **Period:** Inspection period
- **Evidence and fields:**
    - DUMP-REMIT (DUMP): instrument_type, issue_date, amount, purchaser_name, purchaser_account, purchaser_pan, payment_mode, walk_in_flag, id_document_ref
    - DUMP-WIRE (DUMP): txn_date, amount, originator_name, originator_account, originator_address_or_id
    - REG-TPP (REG): sale_date, cust_id_or_walk_in_id, amount, payment_mode
- **Steps:**
    1. Group cash transactions by purchaser (name, phone, PAN or ID) over rolling 1 to 3 days.
    2. Leg A: groups of two or more transactions each below ₹50,000 adding up to ₹50,000 or more (structuring).
    3. Leg B: no identification obtained for the group.
    4. Leg C: frequent walk-in purchasers with no UCIC.
    5. Leg D: no STR considered for groups with a clear pattern.
- **Not complied if:** Any validated group in legs A to D.
- **Observation:** {n} walk-in customers had purchased demand drafts / remitted funds in cash through {m} transactions, each below ₹50,000 but aggregating ₹{amount} on the same / consecutive days, indicating structuring of transactions; the bank had neither identified these customers nor examined them for STR, in contravention of paragraphs 20(6) and 73(2)(i)(b) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-13 Cash transactions above the CTR threshold missing from the Cash Transaction Reports

- **Combines:** R-KYC-48, R-KYC-33 · **Paragraphs:** 51, 53, 39(1)
- **Question:** Re-computing cash transactions per account per month, are there accounts that should have been in the CTR but were not, or were reported late?
- **Period:** Inspection period, month by month
- **Comparison:** Number of accounts in CTR per month against the re-computed number
- **Evidence and fields:**
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr, mode
    - REG-FIU (REG): report_type, period_or_trigger_date, due_date, filing_date, accounts_covered
- **Steps:**
    1. Aggregate cash credits and cash debits per account per month; apply the Rule 3 threshold and the integrally-connected rule of the PML Rules.
    2. Leg A: accounts over the threshold not in that month's CTR.
    3. Leg B: CTR filed after the due date (days of delay).
- **Not complied if:** Any case in legs A and B.
- **Observation:** The bank did not include {n} accounts with cash transactions aggregating ₹{amount} in its Cash Transaction Reports to FIU-IND for {months}, and filed the CTRs for {k} months with delays of {d1} to {d2} days, in contravention of paragraphs 51 and 53 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-14 Third-party cheques deposited and cashed out quickly

- **Combines:** R-KYC-33, R-KYC-60 · **Paragraphs:** 39(4), 68
- **Question:** Are third-party cheques or drafts deposited (especially in new accounts) and followed soon by large cash withdrawals, and were any account payee cheques collected for someone other than the payee?
- **Period:** Inspection period
- **Evidence and fields:**
    - DUMP-CLG (DUMP): instrument_no, amount, payee_name, credited_account, credited_account_name, account_payee_flag, paid_or_collected
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr, mode
    - DUMP-ACCT (DUMP): account_no, open_date
    - REG-ALERT (REG): account_no, scenario, generated_date
- **Steps:**
    1. Cheques collected where the payee name differs from the account name (third-party).
    2. Leg A: account payee cheques among them (paragraph 68), excluding the co-operative credit society exception.
    3. Leg B: cash withdrawal of most of the amount within a few days after the credit, especially in accounts opened in the last 6 months.
    4. Leg C: no alert raised for leg B cases.
- **Not complied if:** Any validated case in legs A to C.
- **Observation:** In {n} accounts, third-party cheques / drafts aggregating ₹{amount} were deposited and followed by large cash withdrawals, which the bank did not monitor, and {m} account payee cheques were collected for persons other than the payee, in contravention of paragraphs 39(4) and 68 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-15 AML alerts that went nowhere

- **Combines:** R-KYC-33, R-KYC-48, R-KYC-17 · **Paragraphs:** 38, 51, 53, 54
- **Question:** Were alerts reviewed in time, closed with reasons, and did suspicious ones lead to an STR within the time limit?
- **Period:** Inspection period
- **Comparison:** Alerts generated and closed per quarter, last 4 quarters
- **Evidence and fields:**
    - REG-ALERT (REG): alert_id, scenario, account_no, generated_date, reviewed_by, closed_date, disposition, rationale, str_ref
    - REG-FIU (REG): report_type, suspicion_concluded_date, filing_date, accounts_covered
- **Steps:**
    1. Leg A: alerts pending beyond the bank's closure timeline (ageing buckets).
    2. Leg B: alerts closed without rationale, or closed in bulk by one user on one day.
    3. Leg C: alerts marked suspicious but no STR, or STR filed after the Rule 8 limit.
    4. Leg D: the same account alerted three or more times and each closed as not suspicious.
- **Not complied if:** Any case in legs A to D.
- **Observation:** Of the {N} alerts generated during {period}, {a} were pending for more than {k} days, {b} were closed without recording reasons, and in {c} cases found suspicious no STR was filed / STR was filed with delay, in contravention of paragraphs 38, 51 and 53 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-16 Accounts opened as minors not refreshed on majority

- **Combines:** R-KYC-36, R-KYC-35 · **Paragraphs:** 41(3)(v), 41(1)
- **Question:** For customers who turned 18, did the bank obtain a fresh photograph and current-standard CDD documents, and did their KYC stay within the periodicity?
- **Period:** Customers who turned 18 before the reference date
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, date_of_birth, minor_flag, risk_category, last_kyc_update_date
    - DUMP-ACCT (DUMP): account_no, cust_id, open_date
    - LOG-KYCUPD (REG): cust_id, updation_date, documents_obtained
- **Steps:**
    1. Population: accounts opened when the customer was under 18, customer now 18 or over.
    2. Leg A: no updation after the 18th birthday with fresh photo and CDD documents.
    3. Leg B: still flagged minor in CBS (guardian still operating).
- **Not complied if:** Any case in legs A and B.
- **Observation:** In {n} accounts opened when the customers were minors, the bank had not obtained fresh photographs and CDD documents on the customers attaining majority, in contravention of paragraph 41(3)(v) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-17 Legal entities with missing beneficial owners and stale KYC

- **Combines:** R-KYC-32, R-KYC-31, R-KYC-37, R-KYC-35 · **Paragraphs:** 37, 32, 33, 34, 35, 36, 41(4), 41(1)
- **Question:** Do legal entity customers have their beneficial owners identified and verified, all constitution documents, and KYC (with beneficial ownership) refreshed at periodic updation?
- **Period:** Reference date
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_type, constitution, pan, risk_category, last_kyc_update_date
    - DUMP-ACCT (DUMP): account_no, cust_id, holder_role
    - LOG-KYCUPD (REG): cust_id, updation_date, change_type, self_declaration_ref
- **Steps:**
    1. Population: non-individual customers (not listed entities).
    2. Leg A: no beneficial owner or senior managing official linked.
    3. Leg B: required constitution documents missing (sample).
    4. Leg C: KYC overdue, or updated without beneficial ownership confirmation.
- **Not complied if:** Any case in legs A to C.
- **Observation:** In {n} accounts of legal entities, the beneficial owners were not identified ({a} cases) and periodic updation of KYC including beneficial ownership information was not carried out ({b} cases), in contravention of paragraphs 37 and 41(4) of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-18 Non-profit organisations receiving foreign or high-value funds without DARPAN, FCRA or EDD

- **Combines:** R-KYC-47, R-KYC-53, R-KYC-18, R-KYC-51 · **Paragraphs:** 50, 63, 19(3), 60
- **Question:** Are NPO customers registered on DARPAN, receiving foreign contributions only through FCRA-permitted accounts, categorised by risk, and given EDD for flows from FATF-listed jurisdictions?
- **Period:** Inspection period
- **Evidence and fields:**
    - DUMP-CUST (DUMP): cust_id, cust_type, constitution, npo_flag, darpan_id, risk_category
    - DUMP-TXN (DUMP): account_no, txn_date, amount, dr_cr, counterparty_country, narration
    - REG-FIU (REG): report_type, period_or_trigger_date, filing_date
- **Steps:**
    1. Population: NPO customers.
    2. Leg A: no DARPAN registration.
    3. Leg B: foreign inward credits to accounts not permitted under FCRA.
    4. Leg C: inward credits from FATF-listed jurisdictions without EDD record.
    5. Leg D: NPO transaction reports (NTR) not filed for the months with reportable NPO transactions.
- **Not complied if:** Any case in legs A to D.
- **Observation:** Of {N} accounts of non-profit organisations, {a} were not registered on the DARPAN portal and {b} received foreign contributions aggregating ₹{amount} in accounts not permitted under FCRA, in contravention of paragraphs 50 and 63 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

#### S-KYC-19 Wire transfers by walk-in customers without identification or complete information

- **Combines:** R-KYC-62, R-KYC-21, R-KYC-49 · **Paragraphs:** 73(1), 73(2)(i)(a), 73(2)(i)(c), 20(5), 73(3)(ii)
- **Question:** For NEFT / RTGS / IMPS sent for non-account holders, was the customer identified at ₹50,000 and above, did the message carry full originator information, and were cross-border ones screened?
- **Period:** Inspection period
- **Evidence and fields:**
    - DUMP-WIRE (DUMP): msg_ref, direction, domestic_or_cross_border, txn_date, amount, originator_name, originator_account, originator_address_or_id, beneficiary_name, beneficiary_account
    - DUMP-REMIT (DUMP): instrument_type, issue_date, amount, purchaser_name, payment_mode, walk_in_flag, id_document_ref
    - REG-SCREEN (REG): run_date, hits, disposition
- **Steps:**
    1. Population: outward wires where the originator is not an account holder.
    2. Leg A: ₹50,000 and above with no identification record.
    3. Leg B: originator information incomplete.
    4. Leg C: cross-border wires not screened against the designated lists.
- **Not complied if:** Any case in legs A to C.
- **Observation:** The bank effected {n} wire transfers aggregating ₹{amount} on behalf of walk-in customers without identifying the originators / without complete originator information, in contravention of paragraphs 20(5) and 73 of the Reserve Bank of India (Urban Co-operative Banks – Know Your Customer) Directions, 2025 dated November 28, 2025.

## Indent: what to call for from the bank

Most evidence is called for as database extracts: one table per source, one row per record, with the listed fields as columns. Registers are captured the same way. Documents are called for only for what a bank does not keep in a database. indent.csv has one row per field, with its data type, the rules that use it, and two blank columns for the bank: its own field name, and whether it captures the field. A field the bank does not capture is tested from files or the physical register on a sample, or the dependent test is marked Not verified.

### A. Database tables

| Table | Source | Fields | Extract window | Used by |
| --- | --- | --- | --- | --- |
| customer_master | DUMP-CUST: Customer master (CBS), all customers with at least one account open at any time in the inspection period | cust_id, cust_name, cust_type, constitution, date_of_birth, minor_flag, nationality, residence_country, pan, form60_flag, pan_verified_flag, pan_verified_date, gstin, gstin_verified_flag, ovd_type, ovd_number_masked, ovd_expiry_date, aadhaar_reference, ckyc_identifier, mobile_no, email, address_current, occupation_or_business, annual_income, risk_category, risk_category_date, risk_review_date, pep_flag, pep_relative_flag, npo_flag, darpan_id, staff_flag, onboarding_mode, onboarding_date, kyc_status, last_kyc_update_date, sanctions_screened_date, deemed_ovd_flag, ovd_current_address_date, ckyc_download_ref, ckyc_consent_flag, id_doubt_date, reidentification_date, aadhaar_linked_mobile, trustee_status_declared_flag, listed_entity_flag, listing_evidence_ref, pan_refusal_date | last 5 years | R-KYC-09, R-KYC-10, R-KYC-11, R-KYC-12, R-KYC-13, R-KYC-14, R-KYC-15, R-KYC-18, R-KYC-19, R-KYC-21, R-KYC-22, R-KYC-23, R-KYC-24, R-KYC-25, R-KYC-27, R-KYC-28, R-KYC-29, R-KYC-30, R-KYC-31, R-KYC-32, R-KYC-33, R-KYC-34, R-KYC-35, R-KYC-36, R-KYC-37, R-KYC-38, R-KYC-39, R-KYC-40, R-KYC-41, R-KYC-43, R-KYC-44, R-KYC-45, R-KYC-46, R-KYC-47, R-KYC-49, R-KYC-51, R-KYC-53, R-KYC-54, R-KYC-58, R-KYC-60, R-KYC-65, S-KYC-01, S-KYC-02, S-KYC-03, S-KYC-04, S-KYC-05, S-KYC-07, S-KYC-08, S-KYC-11, S-KYC-16, S-KYC-17, S-KYC-18 |
| account_master | DUMP-ACCT: Account master (CBS), all accounts open at any time in the inspection period, with holders and operators | account_no, cust_id, holder_role, product_code, account_type, branch_code, open_date, onboarding_mode, status, close_date, close_reason, balance, sanction_amount, transfer_from_branch, transfer_date, debit_hold_flag, freeze_flag, operation_ceased_flag, prisoner_flag, jail_address_proof_date | last 5 years | R-KYC-07, R-KYC-09, R-KYC-10, R-KYC-12, R-KYC-18, R-KYC-25, R-KYC-28, R-KYC-29, R-KYC-30, R-KYC-31, R-KYC-32, R-KYC-35, R-KYC-39, R-KYC-40, R-KYC-42, R-KYC-43, R-KYC-44, R-KYC-46, R-KYC-47, R-KYC-48, S-KYC-01, S-KYC-03, S-KYC-05, S-KYC-06, S-KYC-07, S-KYC-14, S-KYC-16, S-KYC-17 |
| transactions | DUMP-TXN: Transactions (CBS), all debit and credit transactions in the inspection period | txn_id, account_no, txn_date, txn_time, amount, dr_cr, mode, channel, instrument_no, counterparty_name, counterparty_account, counterparty_ifsc, counterparty_country, narration | last 2 years, or the inspection period if longer | R-KYC-10, R-KYC-25, R-KYC-28, R-KYC-33, R-KYC-34, R-KYC-39, R-KYC-40, R-KYC-44, R-KYC-46, R-KYC-48, R-KYC-49, R-KYC-50, R-KYC-51, R-KYC-53, S-KYC-02, S-KYC-03, S-KYC-05, S-KYC-06, S-KYC-07, S-KYC-09, S-KYC-10, S-KYC-13, S-KYC-14, S-KYC-18 |
| remittances_instruments | DUMP-REMIT: Remittances and instruments issued or paid (DD, pay order, banker's cheque, NEFT / RTGS / IMPS outward for walk-in customers, travellers' cheques, at-par cheques) | instrument_type, instrument_no, issue_date, amount, purchaser_name, purchaser_account, purchaser_pan, payment_mode, paid_date, walk_in_flag, id_document_ref | inspection period | R-KYC-11, R-KYC-21, R-KYC-56, R-KYC-63, S-KYC-12, S-KYC-19 |
| wire_transfers | DUMP-WIRE: Wire transfer messages (NEFT, RTGS, IMPS, cross-border), outward and inward, with originator and beneficiary fields | msg_ref, utr, direction, domestic_or_cross_border, txn_date, amount, originator_name, originator_account, originator_address_or_id, beneficiary_name, beneficiary_account, status, bank_role, batch_ref, inward_msg_ref, info_request_date, info_requested_by, info_provided_date | inspection period | R-KYC-21, R-KYC-46, R-KYC-49, R-KYC-51, R-KYC-62, S-KYC-12, S-KYC-19 |
| cheques_clearing | DUMP-CLG: Cheques collected (inward to customers) and paid, with payee details | instrument_no, instrument_date, presented_date, amount, payee_name, credited_account, credited_account_name, account_payee_flag, paid_or_collected | inspection period | R-KYC-56, R-KYC-60, S-KYC-14 |
| kyc_updation_log | LOG-KYCUPD: KYC updation and periodic updation log (CBS or KYC module) | cust_id, updation_date, due_date, mode, channel, change_type, self_declaration_ref, documents_obtained, ack_given_date, intimation_sent_date, address_verified_date, pan_verified_date, ckyc_updated_date, processed_by, bc_id, biometric_auth_ref, declaration_source_contact | inspection period | R-KYC-13, R-KYC-35, R-KYC-36, R-KYC-37, R-KYC-40, R-KYC-44, R-KYC-54, S-KYC-01, S-KYC-05, S-KYC-11, S-KYC-16, S-KYC-17 |
| kyc_notice_log | REG-NOTICE: Log of KYC due intimations and reminders sent to customers (SMS, email, app, letter), as recorded in the bank's system | cust_id, notice_kind, channel, sent_date, kyc_due_date, delivery_status, letter_dispatch_ref | inspection period | R-KYC-38, S-KYC-01 |
| rejected_applications | REG-REJECT: Register of rejected account opening and KYC updation applications | application_id, application_type, applicant_name, date, rejected_by, rejection_reason | inspection period | R-KYC-16, R-KYC-17, R-KYC-23 |
| mobile_change_requests | REG-MOBCHG: Register of requests to change the registered mobile number | cust_id, account_no, onboarding_mode, old_mobile, new_mobile, request_date, request_channel, verification_steps, approved_by, effective_date | inspection period | R-KYC-07, R-KYC-40, S-KYC-03, S-KYC-04, S-KYC-05 |
| aadhaar_exception_db | REG-EXCEPT: Centralised exception database for Aadhaar e-KYC exception handling | cust_id, exception_date, grounds, method_used, authorising_official, concurrent_audit_date | inspection period | R-KYC-23 |
| digital_kyc_log | LOG-DKYC: Digital KYC application records (CAF, watermarked live photographs, OTP logs, officer declarations, activation) | caf_no, cust_id, officer_id, gps, capture_timestamp, customer_otp_mobile, officer_mobile, officer_declaration_otp_time, activation_officer, activation_date, transaction_ref_id | inspection period | R-KYC-24, S-KYC-04 |
| vcip_sessions | LOG-VCIP: V-CIP session records (recordings, activity logs, identification method, audit) | session_id, cust_id, official_id, session_date, id_method, aadhaar_xml_or_qr_date, ckyc_download_date, pan_image_flag, pan_verified_flag, bc_assisted_flag, bc_id, result, concurrent_audit_date, account_activation_date, storage_location, consent_record_ref, video_file_count, call_dropped_flag, fresh_session_flag, negative_list_check_flag, current_address_record_flag, economic_profile_confirmed_flag, recording_timestamp_flag, activity_log_ref | last 12 months, or the inspection period if longer | R-KYC-26, R-KYC-27 |
| sanctions_screening_log | REG-SCREEN: Sanctions and designated list screening log (list downloads and every screening run, with hits and their disposition) | list_name, list_version_date, list_downloaded_date, run_date, run_type, customers_screened, hits, hit_cust_id, disposition, disposed_by, reported_to, reported_date | inspection period | R-KYC-49, R-KYC-50, S-KYC-10, S-KYC-19 |
| freeze_orders | REG-FREEZE: Register of freeze / unfreeze orders and actions under UAPA section 51A and WMD Act section 12A | order_ref, order_date, authority, cust_id, account_no, action_taken, action_date, unfreeze_application_date, forwarded_to_cno_date, trigger_type | inspection period | R-KYC-50, S-KYC-10 |
| fiu_reports | REG-FIU: FIU-IND reports filed (CTR, STR, NTR, CCR, CBWTR) with due dates and acknowledgements | report_type, period_or_trigger_date, suspicion_concluded_date, due_date, filing_date, ack_no, accounts_covered, rectification_date, validation_status | inspection period | R-KYC-17, R-KYC-48, R-KYC-62, S-KYC-03, S-KYC-13, S-KYC-15, S-KYC-18 |
| aml_alerts | REG-ALERT: AML alert register (alerts from the transaction monitoring software and manual red flags) | alert_id, scenario, account_no, cust_id, generated_date, reviewed_by, closed_date, disposition, rationale, str_ref | last 2 years, or the inspection period if longer | R-KYC-19, R-KYC-28, R-KYC-33, R-KYC-48, R-KYC-64, S-KYC-02, S-KYC-03, S-KYC-06, S-KYC-08, S-KYC-14, S-KYC-15 |
| debit_holds | REG-DEBITHOLD: Register of debit holds on highly suspicious transactions / accounts | account_no, cust_id, hold_amount, hold_type, hold_date, basis, approved_by, approver_level, customer_notified_date, notice_channel, explanation_due_date, explanation_received_date, decision, decision_date, decision_notified_date, police_reported_date, police_station, edd_done_date, authority_direction_date, release_date, release_notified_date, direction_complied_date, direction_notified_date | inspection period | R-KYC-57, R-KYC-58, S-KYC-03, S-KYC-09 |
| debit_hold_complaints | REG-GRIEV: MIS of complaints under the highly suspicious transaction / account SOP, and Nodal Officer details | complaint_id, received_date, acknowledged_date, resolved_date, outcome, nodal_officer | inspection period | R-KYC-59, S-KYC-09 |
| ckyc_log | LOG-CKYC: CKYCR upload and download log | cust_id, cust_type, relationship_start_date, upload_date, upload_type, ckyc_identifier, identifier_generated_date, identifier_communicated_date, update_obtained_date, update_uploaded_date, ckycr_update_alert_date, record_retrieved_date, nftf_otp_flag, rejection_reason | last 2 years, or the inspection period if longer | R-KYC-25, R-KYC-54, S-KYC-06, S-KYC-11 |
| pep_register | REG-PEP: PEP register with senior management approvals and source of funds / wealth records | cust_id, pep_type, identified_date, source_of_funds_record, approval_type, approved_by, approval_date, monitoring_level | inspection period | R-KYC-41, S-KYC-08 |
| third_party_reliance | REG-RELIANCE: Register of cases where the bank relied on CDD by a third party or a professional intermediary, and of intermediary / pooled accounts | cust_id, third_party_name, third_party_regulator, third_party_country, records_obtained_date, account_type, sub_account_bo_identified, undertaking_ref, edd_done_date | inspection period | R-KYC-22, R-KYC-32, R-KYC-42 |
| correspondent_relationships | REG-CORR: Correspondent banking and similar relationships | respondent_bank, country, start_date, due_diligence_record, senior_mgmt_approval_date, board_post_facto_date, shell_bank_check, aml_controls_assessment, payable_through_flag, aml_responsibilities_documented, shell_bank_use_confirmation, respondent_kyc_policy_obtained | as on the reference date | R-KYC-61 |
| product_sales | REG-TPP: Sales of third-party products and the bank's own products of ₹50,000 and above | sale_date, product, customer_type, cust_id_or_walk_in_id, amount, payment_mode, pan, pan_verified_flag | inspection period | R-KYC-21, R-KYC-63, S-KYC-12 |
| at_par_cheques | REG-ATPAR: Register of 'at par' cheques issued and the drawing arrangement with the sponsor commercial bank | cheque_no, issue_date, amount, applicant_name, applicant_account, beneficiary, payment_mode, crossed_account_payee, walk_in_flag, dishonoured_flag | inspection period | R-KYC-65 |
| fatca_crs_filings | REG-FATCA: FATCA / CRS registration, Form 61B or nil reports, and High-Level Monitoring Committee records | registration_no, reporting_year, filing_date, signed_by, committee_meeting_dates | last 2 years, or the inspection period if longer | R-KYC-55 |
| staff_screening_training | REG-HR: Staff screening at recruitment and KYC / AML training records | employee_id, role, joining_date, screening_done, training_course, training_date | inspection period | R-KYC-08, R-KYC-27, S-KYC-04 |
| information_disclosures | REG-DISCLOSE: Register of customer information requests from agencies and disclosures made | request_date, requesting_agency, legal_basis, information_given, approved_by | inspection period | R-KYC-52 |
| system_parameters | INFO-SYSTEM: System demonstration and configuration (CBS parameters, AML software scenarios and thresholds, screening tool, digital KYC and V-CIP applications, access logs) | system_name, module, parameter, value, demo_date | last 2 years, or the inspection period if longer | R-KYC-04, R-KYC-14, R-KYC-18, R-KYC-19, R-KYC-23, R-KYC-24, R-KYC-25, R-KYC-26, R-KYC-28, R-KYC-33, R-KYC-40, R-KYC-41, R-KYC-46, R-KYC-49, R-KYC-57, R-KYC-64, S-KYC-02 |

### B. Documents (only what is not in a database)

| Source | What to call for | What the inspector reads from it | Used by |
| --- | --- | --- | --- |
| POL-KYC | KYC / AML / CFT policy approved by the Board or a delegated committee, with the Customer Acceptance Policy, risk categorisation, CIP, transaction monitoring and periodic updation sections | policy_text, approval_authority, approval_date, board_resolution_ref, delegation_resolution_ref | R-KYC-01, R-KYC-02, R-KYC-05, R-KYC-06, R-KYC-10, R-KYC-12, R-KYC-18, R-KYC-35 |
| POL-OTHER | Other Board-approved policies and SOPs on KYC matters (mobile number change, debit hold / highly suspicious accounts SOP, V-CIP SOP, correspondent banking, Know Your Employee, risk-based approach controls) | policy_name, policy_text, approval_authority, approval_date | R-KYC-07, R-KYC-08, R-KYC-27, R-KYC-51, R-KYC-55, R-KYC-57, R-KYC-61, R-KYC-62 |
| MIN-BOARD | Minutes and agenda notes of the Board, Audit Committee and other committees on KYC / AML items | meeting_date, body, agenda_item, decision | R-KYC-01, R-KYC-03, R-KYC-04, R-KYC-05, R-KYC-06, R-KYC-65 |
| AUD | Audit and assessment reports on KYC / AML (concurrent audit, internal audit, independent compliance evaluation, statutory audit LFAR remarks, IS audit, VAPT and security audit of V-CIP) | report_type, period_covered, auditor, date, kyc_findings, compliance_status | R-KYC-05, R-KYC-26, R-KYC-48, R-KYC-55 |
| COM-AUTH | Communications with FIU-IND, RBI, MHA, the Central Nodal Officer and police (letters, emails, portal acknowledgements) | authority, subject, sent_date, reference_no, acknowledgement | R-KYC-03, R-KYC-06, R-KYC-34, R-KYC-39, R-KYC-46, R-KYC-50, R-KYC-51, R-KYC-53 |
| INFO-RA | ML / TF risk assessment documents (bank-wide and for new products, practices and technologies) | assessment_title, scope, date, approved_by, risk_ratings, mitigation_measures | R-KYC-03, R-KYC-04 |
| INFO-FORMS | Customer-facing formats and system outputs (account opening forms, passbook and statement formats, mobile app and internet banking screens, SMS and letter templates, branch and website notices) | format_name, version_date, sample_copy | R-KYC-02, R-KYC-10, R-KYC-20, R-KYC-30, R-KYC-31, R-KYC-38, R-KYC-45, R-KYC-52, R-KYC-59 |
| INFO-FILES | Sample of customer files and records that the inspector selects (account opening forms and KYC documents, digital KYC CAFs and photographs, V-CIP recordings) | cust_id, file_type, file_contents | R-KYC-10, R-KYC-24, R-KYC-26, R-KYC-27, R-KYC-32, R-KYC-44 |
| AGR | Agreements and arrangements (unregulated entities in wire transfers, BC agreements, V-CIP and cloud technology providers, third-party product tie-ups, at-par cheque arrangement) | counterparty, agreement_type, date, obligation_clauses, termination_clause, data_ownership_clause, last_review_date | R-KYC-05, R-KYC-26, R-KYC-52, R-KYC-62, R-KYC-65 |

## Sub-item trace

The Direction text breaks into 660 units: every paragraph, clause, sub-clause, item, proviso, explanation, illustration and table row. trace.yaml tags each unit to the rule or scenario step that tests it (for example R-KYC-27.5 is step 5 of R-KYC-27), or gives the reason it carries no testable requirement. The build fails on any untagged unit or any tag that points to a step that does not exist.

- Tested by a named step: 447
- Lead-in text, tested through its sub-items: 60
- No testable requirement (definitions, options, explanations, repeal and savings): 153

coverage.csv lists every unit with its steps or reason.

## Paragraph coverage

| Paragraph | Rules and scenarios | No test, because |
| --- | --- | --- |
| 1 |  | Short title |
| 2 |  | Commencement |
| 3 |  | Applicability (all UCBs) |
| 4(1) | R-KYC-06, R-KYC-10, R-KYC-28, R-KYC-32, R-KYC-47 | Definitions; definitions that set a test threshold are cited by the rules that use them, and the operative parts of the OVD definition (deemed OVD proviso, name-change explanation) are tagged to R-KYC-10 step 7 in trace.yaml |
| 4(2) | R-KYC-10, R-KYC-57, R-KYC-58, S-KYC-03 | Definitions; definitions that set a test threshold are cited by the rules that use them, and the operative parts of the OVD definition (deemed OVD proviso, name-change explanation) are tagged to R-KYC-10 step 7 in trace.yaml |
| 4(3) |  | Definitions; definitions that set a test threshold are cited by the rules that use them, and the operative parts of the OVD definition (deemed OVD proviso, name-change explanation) are tagged to R-KYC-10 step 7 in trace.yaml |
| 5(1) | R-KYC-01 |  |
| 5(2) | R-KYC-01 |  |
| 5(3) | R-KYC-02, R-KYC-07, R-KYC-61, S-KYC-04 |  |
| 6 |  | Cross-reference to paragraph 5 |
| 7 | R-KYC-02 |  |
| 8 | R-KYC-02 |  |
| 9(1) | R-KYC-03 |  |
| 9(2) | R-KYC-03 |  |
| 9(3) | R-KYC-03 |  |
| 10 | R-KYC-01, R-KYC-03 |  |
| 11(1) | R-KYC-05 |  |
| 11(2) | R-KYC-05 |  |
| 11(3) | R-KYC-05 |  |
| 11(4) | R-KYC-05 |  |
| 11(5) | R-KYC-05 |  |
| 12 | R-KYC-05 |  |
| 13(1) | R-KYC-06 |  |
| 13(2) | R-KYC-06 |  |
| 13(3) | R-KYC-06 |  |
| 14(1) | R-KYC-06 |  |
| 14(2) | R-KYC-06 |  |
| 15 | R-KYC-01 |  |
| 16(1) | R-KYC-02, R-KYC-09, S-KYC-04 |  |
| 16(2) | R-KYC-02, R-KYC-10, R-KYC-17 |  |
| 16(3) | R-KYC-02, R-KYC-10 |  |
| 16(4) | R-KYC-02, R-KYC-10 |  |
| 16(5) | R-KYC-02, R-KYC-10 |  |
| 16(6) | R-KYC-02, R-KYC-11 |  |
| 16(7) | R-KYC-02, R-KYC-12 |  |
| 16(8) | R-KYC-02, R-KYC-12 |  |
| 16(9) | R-KYC-02, R-KYC-49 |  |
| 16(10) | R-KYC-02, R-KYC-13 |  |
| 16(11) | R-KYC-02, R-KYC-14 |  |
| 16(12) | R-KYC-02, R-KYC-15 |  |
| 17 | R-KYC-02, R-KYC-16 |  |
| 18 | R-KYC-02, R-KYC-17 |  |
| 19(1) | R-KYC-18, S-KYC-02 |  |
| 19(2) | R-KYC-02, R-KYC-18 |  |
| 19(3) | R-KYC-18, S-KYC-08, S-KYC-18 |  |
| 19(4) | R-KYC-02, R-KYC-20 |  |
| 20(1) | R-KYC-10 |  |
| 20(2) | R-KYC-21 |  |
| 20(3) | R-KYC-21 |  |
| 20(4) | R-KYC-21 |  |
| 20(5) | R-KYC-21, S-KYC-12, S-KYC-19 |  |
| 20(6) | R-KYC-21, S-KYC-12 |  |
| 20(7) | R-KYC-02 |  |
| 21(1) | R-KYC-22 |  |
| 21(2) | R-KYC-22 |  |
| 21(3) | R-KYC-22 |  |
| 21(4) | R-KYC-22 |  |
| 21(5) | R-KYC-22 |  |
| 22(1) | R-KYC-10, R-KYC-14, R-KYC-23 |  |
| 22(2) | R-KYC-10, R-KYC-14, R-KYC-23 |  |
| 22(3) | R-KYC-10, R-KYC-14, R-KYC-23 |  |
| 22(4) | R-KYC-10, R-KYC-14, R-KYC-23 |  |
| 22(5) | R-KYC-10, R-KYC-14, R-KYC-23 |  |
| 22(6) | R-KYC-10, R-KYC-14, R-KYC-23 |  |
| 23(1) | R-KYC-24 |  |
| 23(2) | R-KYC-24 |  |
| 23(3) | R-KYC-24 |  |
| 23(4) | R-KYC-24 |  |
| 23(5) | R-KYC-24 |  |
| 23(6) | R-KYC-24 |  |
| 23(7) | R-KYC-24 |  |
| 23(8) | R-KYC-24 |  |
| 23(9) | R-KYC-24, S-KYC-04 |  |
| 23(10) | R-KYC-24 |  |
| 23(11) | R-KYC-24 |  |
| 23(12) | R-KYC-24 |  |
| 23(13) | R-KYC-24 |  |
| 23(14) | R-KYC-24 |  |
| 24(1) | R-KYC-25 |  |
| 24(2) | R-KYC-07, R-KYC-25 |  |
| 24(3) | R-KYC-25, S-KYC-06 |  |
| 24(4) | R-KYC-25, S-KYC-06 |  |
| 24(5) | R-KYC-25, S-KYC-06 |  |
| 24(6) | R-KYC-25, S-KYC-06 |  |
| 24(7) | R-KYC-25, S-KYC-06 |  |
| 24(8) | R-KYC-25, S-KYC-06 |  |
| 24(9) | R-KYC-25, S-KYC-06 |  |
| 25(1) | R-KYC-26, R-KYC-27 |  |
| 25(2) | R-KYC-26 |  |
| 25(3) | R-KYC-26 |  |
| 26(1) | R-KYC-26 |  |
| 26(2) | R-KYC-13, R-KYC-23, R-KYC-27 |  |
| 26(3) | R-KYC-27 |  |
| 27(1) | R-KYC-28, S-KYC-07 |  |
| 27(2) | R-KYC-28, S-KYC-07 |  |
| 27(3) | R-KYC-28, S-KYC-07 |  |
| 27(4) | R-KYC-28, S-KYC-07 |  |
| 28 | R-KYC-29 |  |
| 29 | R-KYC-30 |  |
| 30(1) | R-KYC-30 |  |
| 30(2) | R-KYC-30 |  |
| 30(3) | R-KYC-30 |  |
| 30(4) | R-KYC-30 |  |
| 30(5) | R-KYC-30 |  |
| 30(6) | R-KYC-30 |  |
| 30(7) | R-KYC-30 |  |
| 30(8) | R-KYC-30 |  |
| 31 | R-KYC-30 |  |
| 32(1) | R-KYC-31, S-KYC-17 |  |
| 32(2) | R-KYC-31, S-KYC-17 |  |
| 32(3) | R-KYC-31, S-KYC-17 |  |
| 32(4) | R-KYC-31, S-KYC-17 |  |
| 32(5) | R-KYC-31, S-KYC-17 |  |
| 32(6) | R-KYC-31, S-KYC-17 |  |
| 32(7) | R-KYC-31, S-KYC-17 |  |
| 33(1) | R-KYC-31, S-KYC-17 |  |
| 33(2) | R-KYC-31, S-KYC-17 |  |
| 33(3) | R-KYC-31, S-KYC-17 |  |
| 33(4) | R-KYC-31, S-KYC-17 |  |
| 33(5) | R-KYC-31, S-KYC-17 |  |
| 33(6) | R-KYC-31, S-KYC-17 |  |
| 34(1) | R-KYC-31, S-KYC-17 |  |
| 34(2) | R-KYC-31, S-KYC-17 |  |
| 34(3) | R-KYC-31, S-KYC-17 |  |
| 34(4) | R-KYC-31, S-KYC-17 |  |
| 34(5) | R-KYC-31, S-KYC-17 |  |
| 34(6) | R-KYC-31, S-KYC-17 |  |
| 34(7) | R-KYC-31, S-KYC-17 |  |
| 35(1) | R-KYC-31, S-KYC-17 |  |
| 35(2) | R-KYC-31, S-KYC-17 |  |
| 35(3) | R-KYC-31, S-KYC-17 |  |
| 35(4) | R-KYC-31, S-KYC-17 |  |
| 35(5) | R-KYC-31, S-KYC-17 |  |
| 36(1) | R-KYC-31, S-KYC-17 |  |
| 36(2) | R-KYC-31, S-KYC-17 |  |
| 36(3) | R-KYC-31, S-KYC-17 |  |
| 37(1) | R-KYC-32, S-KYC-17 |  |
| 37(2) | R-KYC-32, S-KYC-17 |  |
| 38 | R-KYC-33, S-KYC-02, S-KYC-03, S-KYC-08, S-KYC-15 |  |
| 39(1) | R-KYC-33, S-KYC-03, S-KYC-13 |  |
| 39(2) | R-KYC-33 |  |
| 39(3) | R-KYC-33, S-KYC-03 |  |
| 39(4) | R-KYC-33, S-KYC-14 |  |
| 40(1) | R-KYC-19, S-KYC-02 |  |
| 40(2) | R-KYC-19, R-KYC-34 |  |
| 41(1) | R-KYC-02, R-KYC-35, S-KYC-01, S-KYC-02, S-KYC-11, S-KYC-16, S-KYC-17 |  |
| 41(2) | R-KYC-35, S-KYC-01 |  |
| 41(3) | R-KYC-02, R-KYC-36, S-KYC-16 |  |
| 41(4) | R-KYC-37, S-KYC-17 |  |
| 41(5) | R-KYC-02, R-KYC-13, R-KYC-36, S-KYC-01 |  |
| 41(6) | R-KYC-38 |  |
| 41(7) | R-KYC-38, S-KYC-01 |  |
| 42 | R-KYC-02, R-KYC-39 |  |
| 43(1) | R-KYC-40 |  |
| 43(2) | R-KYC-07, R-KYC-40, S-KYC-04, S-KYC-05 |  |
| 43(3) | R-KYC-40, S-KYC-05 |  |
| 43(4) | R-KYC-13, R-KYC-40, S-KYC-05 |  |
| 43(5) | R-KYC-40, S-KYC-05 |  |
| 43(6) | R-KYC-18, R-KYC-40, S-KYC-05 |  |
| 44(1) | R-KYC-41, S-KYC-08 |  |
| 44(2) | R-KYC-41, S-KYC-08 |  |
| 45(1) | R-KYC-42 |  |
| 45(2) | R-KYC-42 |  |
| 45(3) | R-KYC-42 |  |
| 45(4) | R-KYC-32, R-KYC-42 |  |
| 45(5) | R-KYC-22 |  |
| 45(6) | R-KYC-22 |  |
| 46(1) | R-KYC-43 |  |
| 46(2) | R-KYC-43 |  |
| 46(3) | R-KYC-43 |  |
| 47(1) | R-KYC-44 |  |
| 47(2) | R-KYC-44 |  |
| 47(3) | R-KYC-44 |  |
| 48(1) | R-KYC-45 |  |
| 48(2) | R-KYC-45 |  |
| 49(1) | R-KYC-46 |  |
| 49(1A) | R-KYC-58, S-KYC-09 |  |
| 49(2) | R-KYC-46 |  |
| 49(3) | R-KYC-46 |  |
| 49(4) | R-KYC-46 |  |
| 49(5) | R-KYC-46 |  |
| 49(6) | R-KYC-46 |  |
| 49(7) | R-KYC-46 |  |
| 50 | R-KYC-47, S-KYC-18 |  |
| 51 | R-KYC-48, S-KYC-03, S-KYC-13, S-KYC-15 |  |
| 52 | R-KYC-48 |  |
| 53 | R-KYC-48, S-KYC-13, S-KYC-15 |  |
| 54 | R-KYC-33, S-KYC-02, S-KYC-03, S-KYC-15 |  |
| 55(1) | R-KYC-49 |  |
| 55(2) | R-KYC-49, S-KYC-10 |  |
| 55(3) | R-KYC-50, S-KYC-10 |  |
| 55(4) | R-KYC-50, S-KYC-10 |  |
| 56(1) | R-KYC-50 |  |
| 56(2) | R-KYC-49 |  |
| 56(3) | R-KYC-49, S-KYC-10 |  |
| 56(4) | R-KYC-50, S-KYC-10 |  |
| 56(5) | R-KYC-50 |  |
| 56(6) | R-KYC-49 |  |
| 56(7) | R-KYC-50 |  |
| 56(8) | R-KYC-50 |  |
| 56(9) | R-KYC-50 |  |
| 57 | R-KYC-49, S-KYC-10 |  |
| 58(1) | R-KYC-49 |  |
| 58(2) | R-KYC-49 |  |
| 59 | R-KYC-51 |  |
| 60(1) | R-KYC-51, S-KYC-18 |  |
| 60(2) | R-KYC-51, S-KYC-18 |  |
| 60(3) | R-KYC-51, S-KYC-18 |  |
| 61 |  | Encouragement to use technology for name screening |
| 62(1) | R-KYC-52 |  |
| 62(2) | R-KYC-52 |  |
| 62(3) | R-KYC-52 |  |
| 62(4) | R-KYC-52 |  |
| 63 | R-KYC-53, S-KYC-18 |  |
| 64(1) |  | Information (CERSAI notified as CKYCR) |
| 64(2) | R-KYC-54, S-KYC-11 |  |
| 64(3) |  | Information (CERSAI operational guidelines) |
| 64(4) | R-KYC-54 |  |
| 64(5) | R-KYC-54 |  |
| 64(6) | R-KYC-54 |  |
| 64(7) | R-KYC-54, S-KYC-11 |  |
| 64(8) | R-KYC-54, S-KYC-11 |  |
| 64(9) | R-KYC-36, S-KYC-11 |  |
| 64(10) | R-KYC-54, S-KYC-11 |  |
| 65(1) | R-KYC-55 |  |
| 65(2) | R-KYC-55 |  |
| 65(3) | R-KYC-55 |  |
| 65(4) | R-KYC-55 |  |
| 65(5) | R-KYC-55 |  |
| 65(6) | R-KYC-55 |  |
| 66 | R-KYC-56 |  |
| 67(1) | R-KYC-57, S-KYC-03 |  |
| 67(2) | R-KYC-02, R-KYC-57, S-KYC-09 |  |
| 67(3) | R-KYC-58, S-KYC-09 |  |
| 67(4) | R-KYC-58, S-KYC-09 |  |
| 67(5) | R-KYC-58, S-KYC-09 |  |
| 67(6) | R-KYC-58, S-KYC-09 |  |
| 67(7) | R-KYC-58 |  |
| 67(8) | R-KYC-58, S-KYC-09 |  |
| 67(9) | R-KYC-59, S-KYC-09 |  |
| 68 | R-KYC-60, S-KYC-14 |  |
| 69 | R-KYC-11 |  |
| 70 | R-KYC-11, S-KYC-12 |  |
| 71(1) | R-KYC-04 |  |
| 71(2) | R-KYC-04 |  |
| 72(1) | R-KYC-61 |  |
| 72(2) | R-KYC-61 |  |
| 72(3) | R-KYC-61 |  |
| 72(4) | R-KYC-61 |  |
| 72(5) | R-KYC-61 |  |
| 72(6) | R-KYC-61 |  |
| 72(7) | R-KYC-61 |  |
| 72(8) | R-KYC-61 |  |
| 72(9) | R-KYC-61 |  |
| 72(10) | R-KYC-61 |  |
| 73(1) | R-KYC-62, S-KYC-19 |  |
| 73(2) | R-KYC-21, R-KYC-46, R-KYC-62, S-KYC-12, S-KYC-19 |  |
| 73(3) | R-KYC-46, R-KYC-49, R-KYC-62, S-KYC-19 |  |
| 74(1) | R-KYC-63, S-KYC-12 |  |
| 74(2) | R-KYC-63 |  |
| 75 | R-KYC-10, R-KYC-13 |  |
| 76(1) | R-KYC-21 |  |
| 76(2) | R-KYC-46 |  |
| 76(3) | R-KYC-64 |  |
| 76(4) | R-KYC-63 |  |
| 76(5) | R-KYC-63 |  |
| 77(1) | R-KYC-65 |  |
| 77(2) | R-KYC-65 |  |
| 77(3) | R-KYC-65 |  |
| 78(1) | R-KYC-08 |  |
| 78(2) | R-KYC-08 |  |
| 78(3) | R-KYC-08 |  |
| 79 |  | Repeal |
| 80(1) |  | Saving |
| 80(2) |  | Saving |
| 80(3) |  | Saving |
| 81 |  | Other laws not barred |
| 82 |  | Interpretation by RBI |
