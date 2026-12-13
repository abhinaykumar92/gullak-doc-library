import json
from datetime import datetime, timezone, timedelta

ist = timezone(timedelta(hours=5, minutes=30))
now_ist = datetime.now(ist).isoformat(timespec="seconds")

briefs = [
    {
        "id": "rbi-ucb-vishwanathan-committee-2021",
        "date": "2021-08-23",
        "source": "Reserve Bank of India (Expert Committee on Primary UCBs)",
        "source_type": "rbi_committee",
        "doc_kind": "report",
        "theme": "regulation_supervision",
        "title": "N.S. Vishwanathan Expert Committee Report on Primary (Urban) Co-operative Banks",
        "subtitle": "The blueprint that created India's four-tier UCB regulatory framework, differentiated capital rules, and the Umbrella Organisation.",
        "reading_time_min": 6,
        "pages_or_length": "Landmark RBI Committee Report",
        "authors_and_reviewers": "Chaired by Shri N. S. Vishwanathan (Former Deputy Governor, RBI)",
        "applies_to": ["Urban Co-operative Banks", "Tier 1 to Tier 4 UCBs", "NUCFDC Umbrella Organisation"],
        "official_url": "https://m.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=52094",
        "official_label": "RBI Press Release & Report (Aug 23, 2021)",
        "summary": "Replaced one-size-fits-all UCB regulation with a four-tier structure based on deposit size, pairing simpler rules for small Tier 1 banks with commercial-bank-grade capital and governance for Tier 3 and Tier 4 UCBs.",
        "why_it_matters": "Almost every active 2025-2026 RBI Master Direction for UCBs (CRAR, net worth, Board of Management, and NUCFDC) traces directly back to this committee report.",
        "plain_english": {
            "analogy": "Treating a neighborhood Rs 40 crore UCB like a Rs 15,000 crore multi-state bank either crushes small banks with paperwork or under-regulates large ones. The committee split UCBs into four clear weight classes.",
            "bottom_line": "Small UCBs get simpler compliance if they stay conservative; large Tier 3 and Tier 4 UCBs get wider business powers only when they hold higher capital and professional governance."
        },
        "in_60_seconds": {
            "headline": "Four-tier UCB regulation, differentiated CRAR (9% to 12%), minimum net worth (Rs 2 Cr to Rs 5 Cr), and the Umbrella Organisation.",
            "points": [
                "Grouped all UCBs into four tiers by deposits: Tier 1 (up to Rs 100 Cr), Tier 2 (Rs 100 Cr to Rs 1,000 Cr), Tier 3 (Rs 1,000 Cr to Rs 10,000 Cr), and Tier 4 (above Rs 10,000 Cr).",
                "Set minimum CRAR at 9% for Tier 1 UCBs and stepped up Tier 2 to Tier 4 UCBs to 12% on a glide path.",
                "Recommended Rs 2 crore minimum net worth for single-district Tier 1 UCBs and Rs 5 crore for all other UCBs.",
                "Endorsed setting up a financially strong Umbrella Organisation (now NUCFDC) to provide liquidity, capital, and shared IT infrastructure to member UCBs."
            ]
        },
        "key_numbers": [
            {"label": "UCB Tiers", "value": "4 Tiers", "note": "Deposit-based regulatory segmentation"},
            {"label": "Tier 1 CRAR", "value": "9%", "note": "Minimum capital ratio for small UCBs"},
            {"label": "Tier 2-4 CRAR", "value": "12%", "note": "Stepped-up glide path for larger UCBs"},
            {"label": "Min Net Worth", "value": "Rs 2-5 Cr", "note": "Rs 2 Cr single-district Tier 1; Rs 5 Cr others"}
        ],
        "charts": [
            {
                "title": "UCB Four-Tier Regulatory Framework: Minimum CRAR Thresholds",
                "subtitle": "Capital adequacy floor rises as deposit size and systemic footprint grow.",
                "unit": "% of RWA",
                "data": [
                    {"label": "Tier 1 (Deposits <= Rs 100 Cr)", "value": 9, "display": "9.0%", "tone": "good"},
                    {"label": "Tier 2 (Rs 100 Cr - Rs 1,000 Cr)", "value": 12, "display": "12.0%", "tone": "primary"},
                    {"label": "Tier 3 (Rs 1,000 Cr - Rs 10,000 Cr)", "value": 12, "display": "12.0%", "tone": "primary"},
                    {"label": "Tier 4 (Deposits > Rs 10,000 Cr)", "value": 12, "display": "12.0%", "tone": "warn"}
                ]
            }
        ],
        "sections": [
            {
                "id": "four-tier-architecture",
                "title": "Four-Tier Classification by Deposit Size",
                "level": "Basic",
                "ref": "Chapter 3",
                "lead": "The committee replaced the old Tier I / Tier II split with four clear buckets tied to audited deposits.",
                "table": {
                    "headers": ["Tier", "Deposit Size", "Minimum CRAR", "Core Supervisory Approach"],
                    "rows": [
                        ["Tier 1", "Up to Rs 100 crore", "9%", "Unit banks and single-district banks; simplified norms"],
                        ["Tier 2", "Rs 100 crore to Rs 1,000 crore", "12% (glide path)", "Standard prudential oversight and stronger audit"],
                        ["Tier 3", "Rs 1,000 crore to Rs 10,000 crore", "12% (glide path)", "Mandatory Board of Management and IT governance"],
                        ["Tier 4", "Above Rs 10,000 crore", "12% + Basel III", "Near-universal-bank governance and capital standards"]
                    ]
                }
            },
            {
                "id": "capital-and-net-worth",
                "title": "Capital Raising & Net Worth Strengthening",
                "level": "Applied",
                "ref": "Chapter 4",
                "lead": "Co-operative banks cannot issue ordinary equity on stock exchanges, so the committee leveraged the Banking Regulation (Amendment) Act, 2020.",
                "bullets": [
                    {"label": "Non-refundable share capital", "text": "Allowed issuance of equity shares at a premium and special shares without voting rights to stabilize Tier 1 capital."},
                    {"label": "Glide path for weak banks", "text": "Provided multi-year milestones so smaller UCBs could build net worth through retained earnings or voluntary amalgamation."}
                ]
            },
            {
                "id": "umbrella-and-resolution",
                "title": "Umbrella Organisation & Supervisory Action Framework",
                "level": "Advanced",
                "ref": "Chapters 5-6",
                "lead": "Recommended a dedicated Umbrella Organisation (operationalized as NUCFDC) and a sharper, objective Supervisory Action Framework (SAF).",
                "bullets": [
                    {"label": "Shared IT & CBS backbone", "text": "Envisioned the Umbrella Organisation delivering affordable cloud CBS, cybersecurity SOC, and liquidity lines to Tier 1 and Tier 2 UCBs."},
                    {"label": "Objective SAF triggers", "text": "Tied early supervisory curbs directly to Net NPA, CRAR erosion, and consecutive losses rather than discretionary delays."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Confirm the UCB's current Tier classification against latest audited deposits and verify compliance with the corresponding CRAR glide path.", "ask_who": "CEO / CFO"},
            {"item": "Verify whether minimum net worth (Rs 2 Cr or Rs 5 Cr) is met without relying on unadjusted losses or deferred provisioning.", "ask_who": "Statutory Auditor"},
            {"item": "Check whether the Board has evaluated membership in NUCFDC for shared cybersecurity, CBS, or liquidity support.", "ask_who": "Board / IT Committee"}
        ],
        "challenges": [
            {"title": "Capital raising friction", "detail": "Smaller UCBs still rely mostly on member share-linking to loans and retained profits to meet the 12% CRAR target."},
            {"title": "Governance transition", "detail": "Separating Board of Directors oversight from professional Board of Management execution remains uneven across smaller Tier 2 and Tier 3 banks."}
        ],
        "related_sources": [
            {"title": "RBI Press Release: Expert Committee on Primary (Urban) Co-operative Banks", "url": "https://m.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=52094", "note": "Official August 23, 2021 release"}
        ]
    },
    {
        "id": "rbi-ucb-gandhi-hpc-2015",
        "date": "2015-08-20",
        "source": "Reserve Bank of India (High Powered Committee on UCBs)",
        "source_type": "rbi_committee",
        "doc_kind": "report",
        "theme": "regulation_supervision",
        "title": "R. Gandhi High Powered Committee Report on Urban Co-operative Banks",
        "subtitle": "Introduced the Board of Management concept for UCBs and mapped voluntary conversion paths into commercial or Small Finance Banks.",
        "reading_time_min": 5,
        "pages_or_length": "RBI Publication Report ID 822",
        "authors_and_reviewers": "Chaired by Shri R. Gandhi (Former Deputy Governor, RBI)",
        "applies_to": ["Urban Co-operative Banks", "Multi-State UCBs", "Small Finance Bank Conversion"],
        "official_url": "https://m.rbi.org.in/scripts/PublicationReportDetails.aspx?UrlPage=&ID=822",
        "official_label": "RBI Report ID 822 (Aug 20, 2015)",
        "summary": "Proposed pairing elected Boards of Directors with a professional Board of Management (BoM), setting a Rs 20,000 crore business threshold for voluntary conversion to commercial banks, and opening a conversion route to Small Finance Banks.",
        "why_it_matters": "The mandatory Board of Management requirement in today's RBI UCB Governance Master Direction originated directly from this report.",
        "in_60_seconds": {
            "headline": "Created the Board of Management governance model and set business-size benchmarks for UCB conversion.",
            "points": [
                "Recommended a professional Board of Management (BoM) alongside the elected Board of Directors to separate banking operations from co-operative politics.",
                "Suggested Rs 20,000 crore total business as the benchmark above which Multi-State UCBs should consider converting into joint-stock commercial banks.",
                "Proposed allowing well-managed smaller UCBs to voluntarily convert into Small Finance Banks (SFBs).",
                "Recommended fresh licences only for financially sound co-operative credit societies with at least a 5-year track record."
            ]
        },
        "key_numbers": [
            {"label": "Conversion benchmark", "value": "Rs 20,000 Cr", "note": "Suggested business size for commercial bank conversion"},
            {"label": "Governance reform", "value": "BoM + BoD", "note": "Dual-board model separating credit from politics"},
            {"label": "Credit society track", "value": "5 years", "note": "Minimum track record for new UCB licensing"}
        ],
        "sections": [
            {
                "id": "bom-origin",
                "title": "Why the Board of Management Was Created",
                "level": "Basic",
                "ref": "Recommendation 4",
                "lead": "Elected boards often lacked banking and risk specialists, creating governance failures in large UCBs.",
                "paragraphs": [
                    "The committee recommended keeping elected Boards of Directors for co-operative stewardship while placing credit appraisal, ALM, and operational oversight under a smaller Board of Management with banking, finance, and IT qualifications. RBI later made BoM mandatory for UCBs with deposits of Rs 100 crore and above."
                ]
            },
            {
                "id": "conversion-thresholds",
                "title": "Size Limits and Voluntary Conversion Routes",
                "level": "Applied",
                "ref": "Recommendations 1-2",
                "lead": "Rather than forcing mandatory conversion, the committee linked unrestricted product expansion to corporate conversion.",
                "bullets": [
                    {"label": "Above Rs 20,000 crore", "text": "UCBs choosing not to convert remain restricted to plain-vanilla banking products with calibrated branch expansion."},
                    {"label": "Small Finance Bank route", "text": "Provided a voluntary pathway for well-capitalized UCBs seeking wider geographic and capital-market access."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Check whether the Board of Management is duly constituted with fit-and-proper professionals and meets regularly without BoD interference.", "ask_who": "Company Secretary / CEO"},
            {"item": "Verify clear delegation of credit sanctioning and investment powers between BoD and BoM.", "ask_who": "Compliance Officer"}
        ],
        "challenges": [
            {"title": "Finding qualified BoM members", "detail": "Smaller district UCBs often struggle to attract retired bankers or chartered accountants to serve on the BoM."}
        ],
        "related_sources": [
            {"title": "RBI Publication Report ID 822: High Powered Committee on UCBs", "url": "https://m.rbi.org.in/scripts/PublicationReportDetails.aspx?UrlPage=&ID=822"}
        ]
    },
    {
        "id": "rbi-fsr-june-2026",
        "date": "2026-06-30",
        "source": "Reserve Bank of India (Financial Stability Unit)",
        "source_type": "rbi_report",
        "doc_kind": "report",
        "theme": "macro_stability",
        "title": "RBI Financial Stability Report (June 2026)",
        "subtitle": "Half-yearly systemic stress test covering Scheduled Commercial Banks, Urban Co-operative Banks, NBFCs, and cyber/operational risks.",
        "reading_time_min": 6,
        "pages_or_length": "RBI Flagship Half-Yearly Report",
        "authors_and_reviewers": "Sub-Committee of the Financial Stability and Development Council (FSDC) / RBI",
        "applies_to": ["Scheduled Commercial Banks", "Urban Co-operative Banks", "NBFCs", "Risk & ALM Committees"],
        "official_url": "https://www.rbi.org.in/Scripts/FsReports.aspx",
        "official_label": "RBI Financial Stability Reports Portal",
        "summary": "Evaluates macro-financial resilience of India's banking system under baseline and severe adverse scenarios, with dedicated stress tests for Scheduled and Non-Scheduled UCBs across credit, liquidity, and interest rate shocks.",
        "why_it_matters": "Provides the official macro stress-test benchmarks every UCB ALCO and Risk Management Committee should compare its own ICAAP and liquidity buffers against.",
        "in_60_seconds": {
            "headline": "Tracks bank-group capital buffers, UCB stress-test resilience, unsecured retail credit trends, and third-party cyber risk.",
            "points": [
                "Publishes dedicated macro stress tests for Scheduled and Non-Scheduled UCBs across credit default, liquidity outflow, and interest-rate shocks.",
                "Monitors NBFC-bank funding linkages, unsecured retail loan delinquencies, and microfinance stress.",
                "Highlights cyber resilience, third-party cloud concentration, and digital payment fraud as top non-financial stability risks.",
                "Reviews progress on UCB tier-wise CRAR migration and consolidation of weak entities."
            ]
        },
        "key_numbers": [
            {"label": "Cadence", "value": "Half-yearly", "note": "Published every June and December by RBI"},
            {"label": "UCB coverage", "value": "5 shocks", "note": "Credit, liquidity, interest rate, concentration, and combined"},
            {"label": "Governance body", "value": "FSDC-SC", "note": "Collective assessment of RBI, SEBI, IRDAI, PFRDA"}
        ],
        "sections": [
            {
                "id": "ucb-stress-tests",
                "title": "How RBI Stress-Tests Urban Co-operative Banks",
                "level": "Basic",
                "ref": "Chapter II",
                "lead": "FSR runs standardized single-factor and combined shocks on UCB balance sheets to see how many banks breach minimum CRAR.",
                "bullets": [
                    {"label": "Credit risk shock", "text": "Tests sudden spikes in Gross NPAs (1 SD and 2 SD shocks) and tracks the drop in system-level UCB CRAR."},
                    {"label": "Liquidity shock", "text": "Tests unexpected deposit run-offs over short horizons against liquid SLR and cash holdings."},
                    {"label": "Interest rate shock", "text": "Measures mark-to-market impact on AFS/HFT government securities portfolios when yields rise."}
                ]
            },
            {
                "id": "emerging-risks",
                "title": "Non-Financial Risks: Cyber, AI & Third-Party Concentration",
                "level": "Advanced",
                "ref": "Chapter III",
                "lead": "FSR increasingly treats shared IT vendors and payment-rail outages as systemic stability issues, not just isolated IT bugs.",
                "paragraphs": [
                    "Because hundreds of UCBs rely on a small handful of Core Banking Solution (CBS) and UPI switch vendors, a single ransomware event or API exploit at a vendor can trigger simultaneous outages across multiple banks."
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Compare the UCB's internal credit and liquidity stress-test assumptions with the adverse shock parameters in the latest FSR.", "ask_who": "ALCO / CRO"},
            {"item": "Check AFS/HTM investment duration sensitivity against a 100-200 bps parallel yield shift.", "ask_who": "Treasury Head"}
        ],
        "challenges": [
            {"title": "Tail-risk UCBs", "detail": "While aggregate UCB CRAR looks healthy, a tail of weak Tier 1 and Tier 2 banks remains vulnerable to combined credit and liquidity shocks."}
        ],
        "related_sources": [
            {"title": "RBI Financial Stability Reports Archive", "url": "https://www.rbi.org.in/Scripts/FsReports.aspx"}
        ]
    },
    {
        "id": "rbi-annual-report-2025-26",
        "date": "2026-05-29",
        "source": "Reserve Bank of India",
        "source_type": "rbi_report",
        "doc_kind": "report",
        "theme": "macro_stability",
        "title": "RBI Annual Report 2025-26",
        "subtitle": "Statutory annual review of India's economy, banking regulation, payment fraud trends, and Department of Supervision priorities.",
        "reading_time_min": 5,
        "pages_or_length": "Statutory Annual Report (Sec 53(2) RBI Act)",
        "authors_and_reviewers": "Central Board of Directors, Reserve Bank of India",
        "applies_to": ["All Regulated Entities", "Urban Co-operative Banks", "Boards & Compliance Teams"],
        "official_url": "https://www.rbi.org.in/Scripts/AnnualReportMainDisplay.aspx",
        "official_label": "RBI Annual Reports Portal",
        "summary": "Covers macroeconomic performance, currency management, bank fraud volume and value statistics, regulatory consolidation (2025-26 Master Directions), and the supervisory agenda for the coming year.",
        "why_it_matters": "Chapter VI (Regulation, Supervision and Financial Stability) explicitly signals what RBI inspectors will focus on over the next 12 months.",
        "in_60_seconds": {
            "headline": "Signals RBI's supervisory agenda: regulatory consolidation, digital payment fraud prevention, AI governance, and UCB strengthening.",
            "points": [
                "Details the landmark November 2025 consolidation of over 9,000 legacy circulars into entity-specific Master Directions.",
                "Reports annual banking fraud trends, highlighting the shift from large corporate loan frauds toward high-frequency card and internet/UPI frauds.",
                "Outlines Department of Supervision upgrades in off-site data analytics, SupTech, and cybersecurity inspections.",
                "Tracks progress on UCB amalgamation, tier-wise capital compliance, and NUCFDC operationalization."
            ]
        },
        "key_numbers": [
            {"label": "Legal mandate", "value": "Sec 53(2)", "note": "Submitted annually to Central Government under RBI Act"},
            {"label": "Key chapter", "value": "Chapter VI", "note": "Regulation, Supervision & Financial Stability agenda"},
            {"label": "Fraud shift", "value": "Digital-led", "note": "Card & internet frauds dominate transaction count"}
        ],
        "sections": [
            {
                "id": "supervisory-agenda",
                "title": "Supervisory Priorities for UCBs",
                "level": "Basic",
                "ref": "Chapter VI",
                "lead": "RBI is moving from periodic manual checklists toward continuous off-site surveillance and thematic IT/cyber reviews.",
                "bullets": [
                    {"label": "Regulatory consolidation", "text": "UCBs must map internal policies to the consolidated 2025-2026 DoR, DoS, and FIDD Master Directions."},
                    {"label": "Digital fraud controls", "text": "Heightened focus on mule account detection, transaction velocity limits, and customer grievance turnaround."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Confirm internal compliance registers have retired old withdrawn circulars and now cite the 2025-2026 consolidated UCB Master Directions.", "ask_who": "Chief Compliance Officer"}
        ],
        "challenges": [
            {"title": "Data quality in supervisory returns", "detail": "Automated SupTech checks immediately flag mismatches between audited financials and periodic XBRL returns."}
        ],
        "related_sources": [
            {"title": "RBI Annual Report Portal", "url": "https://www.rbi.org.in/Scripts/AnnualReportMainDisplay.aspx"}
        ]
    },
    {
        "id": "rbi-ombudsman-annual-report-2025-26",
        "date": "2026-12-02",
        "source": "Reserve Bank of India (CEPD)",
        "source_type": "rbi_report",
        "doc_kind": "report",
        "theme": "consumer_protection",
        "title": "RBI Annual Report of the Ombudsman Scheme, 2025-26",
        "subtitle": "Complaint volumes, top grievance categories, bank-group conversion ratios, and the transition to RB-IOS 2026.",
        "reading_time_min": 5,
        "pages_or_length": "RBI CEPD Annual Report (Dec 2, 2026)",
        "authors_and_reviewers": "Consumer Education and Protection Department (CEPD), RBI",
        "applies_to": ["All Banks", "Scheduled UCBs", "Non-Scheduled UCBs (>= Rs 50 Cr deposits)"],
        "official_url": "https://m.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64104",
        "official_label": "RBI Press Release (Dec 2, 2026)",
        "summary": "Reviews customer complaints received at Offices of the RBI Ombudsman (ORBIOs) and CRPC during FY 2025-26, analyzing top pain points (mobile/electronic banking, loans, ATM/debit cards) and setting the stage for RB-IOS 2026.",
        "why_it_matters": "High Ombudsman complaint ratios directly trigger RBI supervisory engagement and cost-recovery penalties against banks.",
        "in_60_seconds": {
            "headline": "Shows where banks fail customers most often: unauthorized digital transactions, loan charges, and slow internal grievance resolution.",
            "points": [
                "Covers all Scheduled UCBs and Non-Scheduled UCBs with deposits of Rs 50 crore and above.",
                "Mobile/electronic banking and loan-related grievances consistently top maintainable complaint categories.",
                "Tracks bank-group-wise complaint conversion ratios and turnaround time at ORBIOs and CRPC.",
                "Reinforces the transition from RB-IOS 2021 to the strengthened Reserve Bank - Integrated Ombudsman Scheme, 2026 (effective July 1, 2026)."
            ]
        },
        "key_numbers": [
            {"label": "UCB threshold", "value": "Rs 50 Cr+", "note": "Non-scheduled UCBs with deposits >= Rs 50 Cr covered"},
            {"label": "Internal SLA", "value": "30 days", "note": "Bank window to resolve before Ombudsman escalation"},
            {"label": "New scheme", "value": "Jul 1, 2026", "note": "RB-IOS 2026 replaces RB-IOS 2021"}
        ],
        "sections": [
            {
                "id": "grievance-hotspots",
                "title": "Where UCBs Lose Ombudsman Cases",
                "level": "Basic",
                "ref": "Chapter 1",
                "lead": "Most adverse awards happen not because the bank was fraudulent, but because it failed to reply within 30 days or lacked documented proof of customer consent.",
                "bullets": [
                    {"label": "Unauthorized digital debits", "text": "Banks must prove zero deficiency in SMS alerts, dispute logging, and shadow-credit timelines."},
                    {"label": "Loan charges & foreclosure", "text": "Undisclosed penal charges or delayed release of original property documents after loan closure trigger automatic compensation."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Review the UCB's quarterly Principal Nodal Officer report for recurring complaint categories and average resolution days.", "ask_who": "Principal Nodal Officer / Customer Service Committee"},
            {"item": "Verify customer grievance policy and website disclosures have been updated to cite RB-IOS, 2026.", "ask_who": "Compliance Officer"}
        ],
        "challenges": [
            {"title": "Unresponsive branch escalation", "detail": "Branch-level complaints left unlogged in the central CRM often escalate directly to RBI CRPC, hurting the bank's complaint ratio."}
        ],
        "related_sources": [
            {"title": "RBI Press Release: Annual Report of Ombudsman Scheme 2025-26", "url": "https://m.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64104"},
            {"title": "Reserve Bank - Integrated Ombudsman Scheme, 2026", "url": "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=62052"}
        ]
    },
    {
        "id": "dicgc-annual-report-2025-26",
        "date": "2026-10-14",
        "source": "Deposit Insurance and Credit Guarantee Corporation (DICGC)",
        "source_type": "rbi_report",
        "doc_kind": "report",
        "theme": "regulation_supervision",
        "title": "DICGC Annual Report 2025-26",
        "subtitle": "Deposit insurance coverage, Risk-Based Premium (RBP) rollout, Section 18A claim settlements, and UCB payout statistics.",
        "reading_time_min": 6,
        "pages_or_length": "DICGC Annual Report (Oct 14, 2026)",
        "authors_and_reviewers": "Deposit Insurance and Credit Guarantee Corporation (Subsidiary of RBI)",
        "applies_to": ["All Insured Banks", "Urban Co-operative Banks", "Depositors"],
        "official_url": "https://www.dicgc.org.in/sites/default/files/2026-10/dicgc-annual-report-2025-26-english-version.pdf",
        "official_label": "DICGC Annual Report 2025-26 (PDF)",
        "summary": "Details DICGC's Deposit Insurance Fund health, the landmark transition from flat-rate to Risk-Based Premium (RBP), standardized enforcement SOPs for premium defaults, and bank-group-wise claim payouts dominated by Urban Co-operative Banks.",
        "why_it_matters": "Under the new Risk-Based Premium framework, well-run UCBs can benefit from lower relative insurance costs while weaker UCBs face higher premia and stricter scrutiny.",
        "in_60_seconds": {
            "headline": "Introduces Risk-Based Premium (RBP) alongside strict 45-day / 90-day Section 18A claim settlement enforcement.",
            "points": [
                "Rolls out the Risk-Based Premium (RBP) framework replacing the legacy flat-rate deposit insurance premium.",
                "Publishes a Standard Operating Procedure (SOP) and formal notice process for banks defaulting on DI premium payments.",
                "Reports bank-group-wise deposit insurance claims settled, where Urban Co-operative Banks remain the primary recipients of Section 18A interim payouts.",
                "Aligns reporting with the 2025 Master Directions on Returns by Insured Banks and strengthens DICGC portfolio stress testing."
            ]
        },
        "key_numbers": [
            {"label": "Deposit cover", "value": "Rs 5 Lakh", "note": "Per depositor in same capacity and right"},
            {"label": "Section 18A SLA", "value": "90 days", "note": "45 days for bank list + 45 days for DICGC payout"},
            {"label": "Major reform", "value": "RBP Model", "note": "Risk-Based Premium framework introduced"},
            {"label": "Published", "value": "Oct 14, 2026", "note": "Covers FY 2025-26 operations"}
        ],
        "charts": [
            {
                "title": "Section 18A Deposit Insurance Payout Timeline (Banks under AID)",
                "subtitle": "Statutory 90-day maximum turnaround split evenly between the bank and DICGC.",
                "unit": "Days from AID",
                "data": [
                    {"label": "Step 1: Bank collects willingness & submits list", "value": 45, "display": "Day 0 to 45", "tone": "primary"},
                    {"label": "Step 2: DICGC verifies & credits depositors", "value": 45, "display": "Day 46 to 90", "tone": "good"},
                    {"label": "Total statutory ceiling under Sec 18A", "value": 90, "display": "90 days max", "tone": "warn"}
                ]
            }
        ],
        "sections": [
            {
                "id": "rbp-framework",
                "title": "Risk-Based Premium (RBP) Framework",
                "level": "Basic",
                "ref": "Chapter 1 & 4.4",
                "lead": "Historically, every bank paid the same flat premium per Rs 100 of assessable deposits regardless of its balance sheet health.",
                "paragraphs": [
                    "The RBP framework links deposit insurance pricing to supervisory risk metrics, creating a direct financial incentive for UCB boards to improve CRAR, reduce Net NPAs, and maintain clean governance."
                ]
            },
            {
                "id": "section-18a-execution",
                "title": "Section 18A Claims Readiness & Premium Compliance",
                "level": "Advanced",
                "ref": "Chapter 4.5",
                "lead": "Banks placed under All Inclusive Directions must deliver clean, deduplicated depositor-wise claim lists within 45 days.",
                "bullets": [
                    {"label": "Same capacity, same right", "text": "CBS systems must cleanly club multiple accounts held by the same depositor and apply lawful loan set-offs without errors."},
                    {"label": "Premium default SOP", "text": "Delayed premium payments attract penal interest and formal statutory notices that can jeopardize insured status under Section 15A."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Confirm timely payment of half-yearly DICGC premia and reconciliation of assessable deposit returns.", "ask_who": "CFO / Accounts Head"},
            {"item": "Verify CBS can generate a clean depositor-wise clubbed balance report (UCIC-level) to meet DICGC data standards.", "ask_who": "IT / CBS Manager"}
        ],
        "challenges": [
            {"title": "Missing UCIC deduplication", "detail": "Older UCB CBS databases with duplicate customer IDs delay Section 18A verification when depositors hold multiple FDs and savings accounts."}
        ],
        "related_sources": [
            {"title": "DICGC Annual Report 2025-26 (Direct PDF)", "url": "https://www.dicgc.org.in/sites/default/files/2026-10/dicgc-annual-report-2025-26-english-version.pdf"},
            {"title": "DICGC Section 18A Claims Settlement FAQs for Banks", "url": "https://www.dicgc.org.in/sites/default/files/2024-09/Claims%20FAQs_Banks_0.pdf"}
        ]
    },
    {
        "id": "nucfdc-6th-annual-report-2025-26",
        "date": "2026-09-29",
        "source": "National Urban Co-operative Finance and Development Corporation (NUCFDC)",
        "source_type": "industry_body",
        "doc_kind": "report",
        "theme": "regulation_supervision",
        "title": "NUCFDC 6th Annual Report (FY 2025-26): Umbrella Organisation for UCBs",
        "subtitle": "Operational progress of India's UCB Umbrella Organisation on shared CBS, cybersecurity, capital raising, and universal membership.",
        "reading_time_min": 5,
        "pages_or_length": "6th Annual Report (Sep 29, 2026)",
        "authors_and_reviewers": "Board of Directors, NUCFDC",
        "applies_to": ["Urban Co-operative Banks", "UCB Boards & IT Teams"],
        "official_url": "https://nucfdc.in/uploads/images/nucfdc-6th-agm-notice-annual-report-fy2026.pdf",
        "official_label": "NUCFDC 6th Annual Report FY2026 (PDF)",
        "summary": "Details NUCFDC's evolution into an operational Umbrella Organisation for 1,400-plus UCBs, backed by RBI's February 2026 private-placement exemption, focusing on affordable shared core banking, cybersecurity, and institutional capacity building.",
        "why_it_matters": "For Tier 1 and Tier 2 UCBs that cannot afford standalone Tier-4-grade SOCs or modern cloud CBS platforms, NUCFDC is the primary shared-infrastructure vehicle.",
        "in_60_seconds": {
            "headline": "NUCFDC is moving from capital mobilization into delivering shared CBS, cybersecurity, and liquidity support across 1,400+ UCBs.",
            "points": [
                "RBI's February 26, 2026 Direction exempted NUCFDC from the 200-person annual private-placement cap so all 1,400+ UCBs can become shareholder members quickly.",
                "Targets a Rs 300 crore capital base (having crossed Rs 242 crore in 2025) to unlock full Umbrella Organisation and future Self-Regulatory Organisation (SRO) roles.",
                "Prioritizes shared technology migration, cybersecurity assurance, and structured capacity-building programs for UCB staff.",
                "Flags technology migration risks across heterogeneous legacy CBS platforms (data conversion, interoperability, and testing)."
            ]
        },
        "key_numbers": [
            {"label": "Target membership", "value": "1,400+ UCBs", "note": "Enabled by RBI Feb 26, 2026 Direction"},
            {"label": "Capital milestone", "value": "Rs 300 Cr", "note": "Target paid-up capital base for full UO/SRO role"},
            {"label": "Core focus", "value": "Shared IT", "note": "Common CBS, SOC cybersecurity & liquidity support"}
        ],
        "sections": [
            {
                "id": "shared-infra-and-risks",
                "title": "Shared Technology & Migration Risks",
                "level": "Basic",
                "ref": "Directors' Report",
                "lead": "Pooling technology demand lowers per-bank compliance cost for Tier 1 to Tier 3 UCBs.",
                "bullets": [
                    {"label": "Migration discipline", "text": "NUCFDC explicitly highlights six migration risks UCBs must manage: data conversion, interoperability, BCP, user acceptance, cybersecurity, and realistic timelines."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Check the UCB's membership status with NUCFDC and evaluate whether shared SOC or CBS services lower IT outsourcing concentration risk.", "ask_who": "CEO / IT Head"}
        ],
        "challenges": [
            {"title": "Fragmented legacy CBS vendors", "detail": "Migrating data cleanly from dozens of local CBS software providers onto a common platform requires rigorous reconciliation."}
        ],
        "related_sources": [
            {"title": "NUCFDC 6th Annual Report FY2025-26 (Direct PDF)", "url": "https://nucfdc.in/uploads/images/nucfdc-6th-agm-notice-annual-report-fy2026.pdf"},
            {"title": "RBI Direction Enabling NUCFDC Membership for All UCBs (Feb 26, 2026)", "url": "https://www.rbi.org.in/scripts/BS_CircularIndexDisplay.aspx?Id=13309"}
        ]
    },
    {
        "id": "fsb-ai-sound-practices-2026",
        "date": "2026-10-15",
        "source": "Financial Stability Board (FSB)",
        "source_type": "fsb",
        "doc_kind": "report",
        "theme": "ai_ml",
        "title": "FSB Sound Practices for Responsible Adoption of AI in the Financial Sector",
        "subtitle": "Global supervisory consensus on AI governance, third-party model concentration, explainability, and systemic risk monitoring.",
        "reading_time_min": 6,
        "pages_or_length": "FSB Final Report P151026-1 (Oct 15, 2026)",
        "authors_and_reviewers": "Financial Stability Board (G20 Global Standard Setter)",
        "applies_to": ["All Banks & UCBs", "AI Governance & Risk Committees", "Model Risk Teams"],
        "official_url": "https://www.fsb.org/uploads/P151026-1.pdf",
        "official_label": "FSB Final Report P151026-1 (Direct PDF)",
        "summary": "Establishes global sound practices for financial institutions deploying generative and predictive AI, focusing on board accountability, model inventory, third-party cloud/LLM concentration, human-in-the-loop controls, and macro-financial correlation risks.",
        "why_it_matters": "RBI's December 2026 RAAI Guidance and MRM Guidance align closely with these FSB sound practices; reading them together shows where global and Indian AI expectations converge.",
        "in_60_seconds": {
            "headline": "Global blueprint for AI in banking: strong model risk governance, third-party concentration limits, and human accountability.",
            "points": [
                "Treats generative AI and agentic workflows as high-risk models requiring formal validation, kill-switches, and continuous drift monitoring.",
                "Flags concentration risk when hundreds of banks rely on the same two or three foundation-model or cloud providers.",
                "Requires clear human accountability: outsourcing an AI model to a fintech vendor never outsources regulatory responsibility.",
                "Calls for standardized AI incident reporting integrated into existing operational resilience frameworks."
            ]
        },
        "key_numbers": [
            {"label": "Issued", "value": "Oct 15, 2026", "note": "Final G20/FSB global report"},
            {"label": "India alignment", "value": "RAAI + MRM", "note": "Mirrors RBI Dec 2026 guidance"},
            {"label": "Top systemic risk", "value": "3rd-party AI", "note": "Shared foundation model & cloud concentration"}
        ],
        "sections": [
            {
                "id": "fsb-governance-pillars",
                "title": "Core Sound Practices for Financial Institutions",
                "level": "Basic",
                "ref": "Section 3",
                "lead": "FSB recommends integrating AI oversight into existing risk committees rather than creating disconnected innovation silos.",
                "bullets": [
                    {"label": "End-to-end AI inventory", "text": "Track both in-house models and vendor-embedded AI (including credit scoring, KYC OCR, and chatbots)."},
                    {"label": "Human-in-the-loop", "text": "High-impact credit rejections, fraud freezes, and AML escalations must retain meaningful human review and audit trails."}
                ]
            },
            {
                "id": "third-party-concentration",
                "title": "Third-Party & Correlated Model Risk",
                "level": "Advanced",
                "ref": "Section 4",
                "lead": "When many banks use identical third-party models, a single hallucination, bias flaw, or API outage hits the entire sector at once.",
                "paragraphs": [
                    "Banks must maintain vendor exit plans, contractual audit rights, and data-leakage clauses preventing customer prompts or loan files from being used to train public vendor models."
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Confirm the bank's AI vendor contracts explicitly prohibit training external models on bank customer data (zero data leakage).", "ask_who": "CISO / Legal"},
            {"item": "Verify every AI tool used in credit, KYC, or customer service is logged in the Model Inventory with a named business owner.", "ask_who": "CRO / IT Head"}
        ],
        "challenges": [
            {"title": "Shadow AI adoption", "detail": "Staff pasting customer spreadsheets or board notes into public AI chat tools creates immediate data leakage risk outside IT visibility."}
        ],
        "related_sources": [
            {"title": "FSB Sound Practices for Responsible Adoption of AI (Direct PDF)", "url": "https://www.fsb.org/uploads/P151026-1.pdf"}
        ]
    },
    {
        "id": "fsb-fire-incident-reporting-2025",
        "date": "2025-04-15",
        "source": "Financial Stability Board (FSB)",
        "source_type": "fsb",
        "doc_kind": "report",
        "theme": "cyber_resilience",
        "title": "FSB Format for Incident Reporting Exchange (FIRE) Final Report",
        "subtitle": "Common global data schema for reporting cyber and operational incidents across financial regulators.",
        "reading_time_min": 4,
        "pages_or_length": "FSB Final Report (Apr 15, 2025)",
        "authors_and_reviewers": "Financial Stability Board",
        "applies_to": ["All Banks & UCBs", "CISOs & Operational Risk Teams"],
        "official_url": "https://www.fsb.org/2025/04/format-for-incident-reporting-exchange-fire-final-report/",
        "official_label": "FSB FIRE Final Report",
        "summary": "Defines a harmonized, phased reporting schema (initial alert, intermediate update, final root-cause report) so banks facing a cyber attack do not waste crisis hours reformatting the same incident for multiple regulators.",
        "why_it_matters": "Directly complements India's strict 6-hour CERT-In and RBI CSITE incident reporting rules by showing how to structure incident data cleanly from hour one.",
        "in_60_seconds": {
            "headline": "Standardizes cyber incident reporting into phased, machine-readable fields covering impact, root cause, and third-party involvement.",
            "points": [
                "Uses a phased model: fast initial notification with core facts, followed by structured updates and a final post-incident report.",
                "Explicitly captures whether a third-party IT/CBS vendor or data leakage was involved.",
                "Reduces reporting fragmentation between central banks, CERT agencies, and data protection boards."
            ]
        },
        "key_numbers": [
            {"label": "India parallel", "value": "6 hours", "note": "CERT-In 70B & RBI CSITE initial reporting window"},
            {"label": "Structure", "value": "3 phases", "note": "Initial alert, intermediate update, final root cause"}
        ],
        "sections": [
            {
                "id": "phased-reporting",
                "title": "Phased Incident Reporting Taxonomy",
                "level": "Basic",
                "ref": "FIRE Schema",
                "lead": "During an active ransomware or data-leakage event, regulators need speed first and root-cause depth second.",
                "bullets": [
                    {"label": "Initial alert", "text": "Timestamp, affected critical service, initial attack vector, and whether customer data or payment rails are impacted."},
                    {"label": "Final report", "text": "Verified root cause, financial loss, data leakage scope, and remediation milestones."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Check that the bank's incident playbook pre-maps a single data template to satisfy RBI CSITE, CERT-In (6-hour), and DPDP breach notices simultaneously.", "ask_who": "CISO"}
        ],
        "challenges": [
            {"title": "Incomplete facts at hour 6", "detail": "CISOs must submit factual initial notices on time and follow up with updates rather than waiting for full forensics."}
        ],
        "related_sources": [
            {"title": "FSB FIRE Final Report", "url": "https://www.fsb.org/2025/04/format-for-incident-reporting-exchange-fire-final-report/"}
        ]
    },
    {
        "id": "bcbs-core-principles-2024",
        "date": "2024-04-25",
        "source": "Basel Committee on Banking Supervision (BIS)",
        "source_type": "bis",
        "doc_kind": "framework",
        "theme": "regulation_supervision",
        "title": "BCBS Revised Core Principles for Effective Banking Supervision (2024)",
        "subtitle": "The 29 global minimum standards for prudential banking regulation and supervision, updated for digitalization, operational resilience, and climate risks.",
        "reading_time_min": 5,
        "pages_or_length": "Basel Committee Standard (Apr 25, 2024)",
        "authors_and_reviewers": "Basel Committee on Banking Supervision (BIS)",
        "applies_to": ["Banking Supervisors", "All Banks & UCBs", "Risk & Compliance Heads"],
        "official_url": "https://www.bis.org/publications/202404-standards-core-principles-effective-banking-supervision",
        "official_label": "BIS Revised Core Principles (2024)",
        "summary": "Updates the 29 Basel Core Principles (used by IMF/World Bank FSAP teams to grade every country's banking supervision) with stronger rules on operational resilience, third-party IT dependencies, business-model sustainability, and climate-related financial risks.",
        "why_it_matters": "These 29 principles are the exact scorecard the IMF uses in India's FSAP, which directly drives RBI's supervisory expectations.",
        "in_60_seconds": {
            "headline": "29 global supervisory standards updated for operational resilience, digital business models, liquidity shocks, and climate risk.",
            "points": [
                "Principles 1 to 13 govern supervisory powers, independence, consolidated oversight, and timely corrective action.",
                "Principles 14 to 29 govern bank-level corporate governance, credit, liquidity, operational resilience, and AML/CFT.",
                "2024 revision elevates operational resilience (Principle 25) to explicitly cover cyber attacks, data integrity, and third-party IT vendors.",
                "Incorporates lessons from the 2023 US/Swiss banking turmoil on fast digital deposit runs and interest rate risk in the banking book (IRRBB)."
            ]
        },
        "key_numbers": [
            {"label": "Core principles", "value": "29", "note": "13 supervisory + 16 bank prudential principles"},
            {"label": "Key update", "value": "Principle 25", "note": "Expanded to full operational & cyber resilience"},
            {"label": "Used by", "value": "IMF FSAP", "note": "Global benchmark for country banking assessments"}
        ],
        "sections": [
            {
                "id": "bcp-2024-shifts",
                "title": "What Changed in the 2024 Revision",
                "level": "Basic",
                "ref": "BCP 2024",
                "lead": "Four themes drove the first major update since 2012: fast digital deposit runs, third-party tech concentration, non-bank linkages, and climate risk.",
                "bullets": [
                    {"label": "Liquidity & IRRBB", "text": "Supervisors must test unrealized bond losses and rapid mobile-banking deposit outflows, not just slow branch queues."},
                    {"label": "Operational resilience", "text": "Banks must map critical operations end-to-end, including fourth-party subcontractors."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Check whether the bank's Board Governance, Operational Resilience, and IRRBB policies align with the 2024 Basel Core Principles updates.", "ask_who": "CRO / Compliance Head"}
        ],
        "challenges": [
            {"title": "Proportionality for small banks", "detail": "Applying Basel standards proportionately to Tier 1 and Tier 2 UCBs requires focusing on core capital, governance, and basic cyber hygiene first."}
        ],
        "related_sources": [
            {"title": "BCBS Revised Core Principles (Apr 2024)", "url": "https://www.bis.org/publications/202404-standards-core-principles-effective-banking-supervision"}
        ]
    },
    {
        "id": "bcbs-operational-resilience-2021",
        "date": "2021-03-31",
        "source": "Basel Committee on Banking Supervision (BIS)",
        "source_type": "bis",
        "doc_kind": "framework",
        "theme": "cyber_resilience",
        "title": "BCBS Principles for Operational Resilience (2021)",
        "subtitle": "Seven global principles requiring banks to assume disruptions will happen, map critical services, and enforce impact tolerances.",
        "reading_time_min": 5,
        "pages_or_length": "Basel Committee Guidelines (Mar 31, 2021)",
        "authors_and_reviewers": "Basel Committee on Banking Supervision (BIS)",
        "applies_to": ["All Banks & UCBs", "BCP, IT & Outsourcing Teams"],
        "official_url": "https://www.bis.org/publications/202103-guidelines-principles-operational-resilience",
        "official_label": "BIS Operational Resilience Principles",
        "summary": "Shifts banking mindset from preventing every outage to guaranteeing that critical operations (payments, deposits, ATM/UPI, clearing) survive severe but plausible cyber, vendor, or physical disruptions within board-approved impact tolerances.",
        "why_it_matters": "Forms the global foundation for RBI's UCB Cybersecurity, Technology Risk, Resilience and Assurance Framework (2026) and IT Outsourcing Master Directions.",
        "in_60_seconds": {
            "headline": "Assume disruption will occur: map critical operations, set maximum downtime tolerances, and test third-party vendors under severe stress.",
            "points": [
                "Defines operational resilience as a bank's ability to deliver critical operations through disruption.",
                "Sets 7 principles: governance, risk management, BCP testing, mapping interconnections, third-party dependency management, incident management, and resilient ICT/cybersecurity.",
                "Requires boards to define explicit 'tolerance for disruption' (maximum acceptable downtime and data loss) for each critical service."
            ]
        },
        "key_numbers": [
            {"label": "Principles", "value": "7", "note": "Governance through cyber & third-party resilience"},
            {"label": "Core shift", "value": "Impact tolerance", "note": "Assume severe outages will occur; cap customer harm"}
        ],
        "sections": [
            {
                "id": "seven-principles",
                "title": "The Seven Principles in Practice for UCBs",
                "level": "Basic",
                "ref": "Principles 1-7",
                "lead": "A Business Continuity Plan that only covers branch power cuts fails if the bank's CBS or UPI switch vendor goes down.",
                "bullets": [
                    {"label": "Mapping dependencies", "text": "List every people, CBS, network, HSM, and cloud dependency behind RTGS/NEFT, UPI, and cash withdrawal."},
                    {"label": "Severe-but-plausible drills", "text": "Test full failover to Disaster Recovery (DR) sites with zero data corruption and realistic recovery times."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Confirm the bank has formally defined RTO and RPO (tolerance for disruption) for CBS, UPI, RTGS/NEFT, and ATM switches and tested them in live DR drills.", "ask_who": "CISO / IT Head"}
        ],
        "challenges": [
            {"title": "Untested vendor DR", "detail": "Many UCBs rely on vendor assurances rather than participating directly in unannounced DR failover drills."}
        ],
        "related_sources": [
            {"title": "BCBS Principles for Operational Resilience", "url": "https://www.bis.org/publications/202103-guidelines-principles-operational-resilience"}
        ]
    },
    {
        "id": "bis-fsi-insights-73-ai-data-2026",
        "date": "2026-03-26",
        "source": "Bank for International Settlements (Financial Stability Institute)",
        "source_type": "bis",
        "doc_kind": "working_paper",
        "theme": "ai_ml",
        "title": "BIS FSI Insights No. 73: In Data We Trust? AI Data Use in Financial Services",
        "subtitle": "How financial supervisors regulate training data quality, lineage, privacy, data leakage, and bias in banking AI models.",
        "reading_time_min": 5,
        "pages_or_length": "BIS FSI Insights No. 73 (Mar 26, 2026)",
        "authors_and_reviewers": "Financial Stability Institute, Bank for International Settlements",
        "applies_to": ["All Banks & UCBs", "AI, Data Governance & Privacy Teams"],
        "official_url": "https://www.bis.org/publications/fsi-insight-73-data-we-trust-emerging-policy-and-supervisory-approaches-ai-data-use-financial-services",
        "official_label": "BIS FSI Insights No. 73",
        "summary": "Examines supervisory expectations for data used to train, fine-tune, and prompt banking AI models, covering data lineage, privacy compliance, synthetic data limits, and controls against sensitive customer data leakage.",
        "why_it_matters": "Directly addresses how banks prevent customer KYC and transaction data leakage when adopting AI tools under both RBI's RAAI Guidance and India's DPDP Act, 2023.",
        "in_60_seconds": {
            "headline": "AI governance starts with data governance: lineage, consent, bias testing, and strict controls against customer data leakage.",
            "points": [
                "Identifies poor data quality, undocumented lineage, and sensitive data leakage through third-party prompts as top AI supervisory concerns.",
                "Highlights that synthetic data can help privacy but still carries re-identification and model-collapse risks.",
                "Calls for joint coordination between financial regulators and data protection authorities."
            ]
        },
        "key_numbers": [
            {"label": "Published", "value": "Mar 26, 2026", "note": "BIS Financial Stability Institute"},
            {"label": "Core risk", "value": "Data leakage", "note": "Customer PII exposed via unvetted AI tools & logs"}
        ],
        "sections": [
            {
                "id": "ai-data-leakage-controls",
                "title": "Preventing Data Leakage & Bias in Banking AI",
                "level": "Applied",
                "ref": "Section 3",
                "lead": "Even a well-designed AI model fails regulatory muster if its training or prompt pipeline leaks customer PII or encodes historical credit bias.",
                "bullets": [
                    {"label": "Data minimization", "text": "Strip or tokenize PAN, Aadhaar, account numbers, and phone numbers before sending records to any external inference API."},
                    {"label": "Lineage & consent", "text": "Document where training datasets originated and confirm lawful consent under data protection statutes (such as DPDP Act, 2023)."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Verify technical Data Loss Prevention (DLP) rules block staff from uploading raw customer KYC or loan files to public generative AI tools.", "ask_who": "CISO / Data Protection Officer"}
        ],
        "challenges": [
            {"title": "Unstructured document leakage", "detail": "Scanned KYC documents and loan sanction notes fed into OCR/LLM tools often leak PII into vendor logs unless explicitly disabled."}
        ],
        "related_sources": [
            {"title": "BIS FSI Insights No. 73 (Mar 26, 2026)", "url": "https://www.bis.org/publications/fsi-insight-73-data-we-trust-emerging-policy-and-supervisory-approaches-ai-data-use-financial-services"}
        ]
    },
    {
        "id": "fatf-scam-compounds-2026",
        "date": "2026-11-05",
        "source": "Financial Action Task Force (FATF)",
        "source_type": "fatf",
        "doc_kind": "report",
        "theme": "aml_fraud",
        "title": "FATF Report: Combating Illicit Financial Flows Linked to Scam Compounds",
        "subtitle": "How organized cyber-scam networks exploit domestic money mule bank accounts, instant payment rails, and virtual assets.",
        "reading_time_min": 5,
        "pages_or_length": "FATF Typology Report (Nov 5, 2026)",
        "authors_and_reviewers": "Financial Action Task Force (FATF)",
        "applies_to": ["All Banks & UCBs", "AML/CFT & Fraud Risk Teams"],
        "official_url": "https://www.fatf-gafi.org/en/news/combating-illicit-financial-flows-linked-to-scam-compounds.html",
        "official_label": "FATF Scam Compounds Report (Nov 5, 2026)",
        "summary": "Maps how transnational cyber-scam syndicates rapidly layer victim funds through rented domestic bank accounts (money mules), split transfers across UPI/IMPS rails, and convert proceeds into stablecoins or cross-border assets.",
        "why_it_matters": "Directly aligns with RBI's November 2026 UCB KYC Amendment Directions on money mule detection and FIU-IND suspicious transaction reporting.",
        "in_60_seconds": {
            "headline": "Organized scam networks rely on domestic money mule accounts and fast payment layering before exiting via virtual assets.",
            "points": [
                "Identifies dormant accounts suddenly seeing high-velocity inbound credits followed by immediate split transfers as a primary mule red flag.",
                "Notes syndicates target smaller banks and UCBs with weaker real-time transaction monitoring as entry points.",
                "Recommends rapid FIU-IND STR filing, immediate lien/freeze coordination with cybercrime cells (I4C / 1930), and device/IP anomaly checks."
            ]
        },
        "key_numbers": [
            {"label": "Published", "value": "Nov 5, 2026", "note": "Latest FATF global typology report"},
            {"label": "Primary rail", "value": "Money mules", "note": "Rented KYC accounts used for rapid layering"},
            {"label": "India link", "value": "UCB KYC 2026", "note": "Matches RBI Nov 2026 mule-control amendments"}
        ],
        "sections": [
            {
                "id": "mule-red-flags",
                "title": "Red-Flag Indicators for UCB Transaction Monitoring",
                "level": "Applied",
                "ref": "Typology Indicators",
                "lead": "Static monthly thresholds miss scam layering that moves funds out in under 15 minutes.",
                "bullets": [
                    {"label": "Dormant-to-burst accounts", "text": "Low-balance or dormant savings accounts suddenly receiving multiple small credits from unrelated geographies and immediately sweeping funds out."},
                    {"label": "Shared devices & KYC mismatches", "text": "Multiple customer accounts accessed from the same device ID, IP address, or newly changed mobile number."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Confirm the UCB's AML system has velocity rules for rapid pass-through credits in newly opened or recently reactivated accounts.", "ask_who": "Principal Officer (AML/PMLA)"},
            {"item": "Verify SOP for same-day action on I4C / National Cyber Crime Reporting Portal freeze requests.", "ask_who": "Operations / Fraud Cell"}
        ],
        "challenges": [
            {"title": "Batch-only AML monitoring", "detail": "End-of-day AML alerts catch mule accounts hours after funds have already exited through UPI or IMPS."}
        ],
        "related_sources": [
            {"title": "FATF Report: Scam Compounds (Nov 5, 2026)", "url": "https://www.fatf-gafi.org/en/news/combating-illicit-financial-flows-linked-to-scam-compounds.html"}
        ]
    },
    {
        "id": "imf-india-fsap-2025",
        "date": "2025-02-27",
        "source": "International Monetary Fund (IMF)",
        "source_type": "imf",
        "doc_kind": "report",
        "theme": "macro_stability",
        "title": "IMF India Financial Sector Assessment Program (FSAP): Financial System Stability Assessment",
        "subtitle": "Independent global health check of India's banks, Urban Co-operative Banks, NBFCs, deposit insurance, and cyber resilience.",
        "reading_time_min": 6,
        "pages_or_length": "IMF Country Report No. 2025/055 (Feb 27, 2025)",
        "authors_and_reviewers": "International Monetary Fund (Monetary and Capital Markets Department)",
        "applies_to": ["Indian Banking Sector", "Urban Co-operative Banks", "Supervisors & Policy Teams"],
        "official_url": "https://www.imf.org/en/publications/cr/issues/2025/02/28/india-financial-sector-assessment-program-financial-system-stability-assessment-562815",
        "official_label": "IMF Country Report 2025/055",
        "summary": "Assesses India's financial system as broadly resilient and well-capitalized following post-2017 reforms, while recommending faster resolution of weak co-operative banks, deeper NBFI liquidity oversight, expanded cyber stress testing, and risk-based deposit insurance.",
        "why_it_matters": "Many of RBI's 2025-2026 reforms (Risk-Based Deposit Insurance Premium, regulatory consolidation, and sharper UCB resolution) directly implement recommendations from this IMF FSAP.",
        "in_60_seconds": {
            "headline": "Confirms strong headline Indian bank resilience while urging faster weak-UCB resolution, risk-based deposit insurance, and cyber stress testing.",
            "points": [
                "Bank solvency stress tests show Indian banks hold sufficient capital even under severe adverse macro scenarios.",
                "Recommends continuing to strengthen Urban Co-operative Bank governance, capital buffers, and timely resolution of non-viable UCBs.",
                "Endorses moving DICGC toward Risk-Based Premiums (subsequently launched in FY 2025-26) and shortening payout timelines.",
                "Urges system-wide cyber resilience testing across critical payment infrastructure and third-party IT providers."
            ]
        },
        "key_numbers": [
            {"label": "Report ID", "value": "CR 2025/055", "note": "Published February 27, 2025"},
            {"label": "System verdict", "value": "Resilient", "note": "Broadly resilient under severe macro shocks"},
            {"label": "UCB priority", "value": "Consolidation", "note": "Timely resolution of weak UCBs & stronger governance"}
        ],
        "sections": [
            {
                "id": "imf-key-recommendations",
                "title": "Key IMF Recommendations Affecting UCBs & Supervision",
                "level": "Basic",
                "ref": "Table 1 (Key Recommendations)",
                "lead": "IMF highlighted four areas where India's regulatory architecture was already moving and needed sustained follow-through.",
                "bullets": [
                    {"label": "Co-operative banks", "text": "Maintain momentum on Vishwanathan Committee four-tier norms, governance upgrades, and decisive resolution of chronically weak entities."},
                    {"label": "Cyber & third-party risk", "text": "Expand cyber mapping and systemic outage testing beyond Tier-1 commercial banks to shared payment and CBS providers."},
                    {"label": "Deposit insurance", "text": "Strengthen DICGC backstop funding and transition to risk-based premia."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Track how RBI's 2025-2026 UCB Master Directions and DICGC Risk-Based Premium rollout affect the bank's medium-term capital and compliance plan.", "ask_who": "Board / CEO"}
        ],
        "challenges": [
            {"title": "Dual-control legacy", "detail": "Even after the 2020 BR Act amendments, administrative coordination with State Registrars of Co-operative Societies remains a practical friction point."}
        ],
        "related_sources": [
            {"title": "IMF India FSAP Country Report No. 2025/055", "url": "https://www.imf.org/en/publications/cr/issues/2025/02/28/india-financial-sector-assessment-program-financial-system-stability-assessment-562815"}
        ]
    },
    {
        "id": "certin-digital-threat-report-2025-26",
        "date": "2025-05-01",
        "source": "CERT-In / CSIRT-Fin",
        "source_type": "certin",
        "doc_kind": "report",
        "theme": "cyber_resilience",
        "title": "CERT-In & CSIRT-Fin BFSI Digital Threat Report",
        "subtitle": "Sector-specific threat intelligence on ransomware, payment API abuse, credential stuffing, and third-party vendor breaches targeting Indian banks.",
        "reading_time_min": 5,
        "pages_or_length": "Joint BFSI Threat Report",
        "authors_and_reviewers": "CERT-In & CSIRT-Fin (MeitY / Ministry of Finance)",
        "applies_to": ["All Banks & UCBs", "CISOs & SOC Teams", "Payment API Teams"],
        "official_url": "https://www.cert-in.org.in/",
        "official_label": "CERT-In Official Portal",
        "summary": "Profiles active threat actors and attack paths targeting India's Banking, Financial Services, and Insurance (BFSI) sector, emphasizing unpatched edge VPNs, payment API vulnerabilities, ransomware extortion, and third-party supply chain compromises.",
        "why_it_matters": "Gives UCB CISOs and IT committees a prioritized threat list tailored to Indian banking infrastructure rather than generic global threat noise.",
        "in_60_seconds": {
            "headline": "Top Indian BFSI cyber threats: exposed edge appliances, payment API flaws, ransomware data leakage, and third-party vendor compromises.",
            "points": [
                "Ransomware groups increasingly pair encryption with double-extortion data leakage of customer KYC and loan records.",
                "Unsecured APIs connecting UCB core banking systems to UPI, IMPS, and fintech partners are high-priority targets.",
                "Emphasizes strict adherence to CERT-In's 6-hour incident reporting rule, 180-day log retention, and continuous SBOM/vulnerability patching."
            ]
        },
        "key_numbers": [
            {"label": "Reporting SLA", "value": "6 hours", "note": "Mandatory CERT-In Section 70B window"},
            {"label": "Log retention", "value": "180 days", "note": "Rolling ICT logs stored within India"},
            {"label": "Top vector", "value": "APIs & Edge", "note": "VPNs, payment gateways & third-party vendors"}
        ],
        "sections": [
            {
                "id": "bfsi-attack-paths",
                "title": "Priority Attack Paths for UCBs",
                "level": "Applied",
                "ref": "Threat Landscape",
                "lead": "Attackers target the weakest exposed edge service or vendor integration rather than brute-forcing core mainframes.",
                "bullets": [
                    {"label": "Data leakage & extortion", "text": "Exfiltrating customer KYC folders before deploying ransomware triggers simultaneous CERT-In, RBI CSITE, and DPDP breach obligations."},
                    {"label": "API authentication", "text": "Enforce mutual TLS, strict IP allowlisting, schema validation, and rate limits on every payment and partner API."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Confirm external-facing VPNs, firewalls, and payment APIs undergo quarterly VAPT by CERT-In empanelled auditors.", "ask_who": "CISO"},
            {"item": "Verify offline immutable backups are tested regularly to defeat ransomware encryption and data-leakage extortion.", "ask_who": "IT Infrastructure Lead"}
        ],
        "challenges": [
            {"title": "Patch lag at small UCBs", "detail": "Delaying critical zero-day patches on internet-facing servers beyond 48 hours leaves UCBs exposed to automated exploitation."}
        ],
        "related_sources": [
            {"title": "CERT-In Official Portal", "url": "https://www.cert-in.org.in/"},
            {"title": "CERT-In Section 70B Directions (Apr 28, 2022)", "url": "https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf"}
        ]
    },
    {
        "id": "meity-india-ai-governance-guidelines-2025",
        "date": "2025-11-05",
        "source": "Ministry of Electronics and Information Technology (MeitY)",
        "source_type": "meity",
        "doc_kind": "framework",
        "theme": "ai_ml",
        "title": "MeitY IndiaAI Governance Guidelines",
        "subtitle": "India's national techno-legal AI governance architecture anchored in seven core principles and sector-regulator primacy.",
        "reading_time_min": 5,
        "pages_or_length": "MeitY National Guidelines",
        "authors_and_reviewers": "Ministry of Electronics and Information Technology (MeitY)",
        "applies_to": ["All Banks & UCBs", "Fintechs", "AI & Legal Compliance Teams"],
        "official_url": "https://www.meity.gov.in/",
        "official_label": "MeitY Official Portal",
        "summary": "Sets out India's pro-innovation, risk-proportionate AI governance framework built on existing laws (IT Act, DPDP Act 2023) and sector regulators like RBI rather than a single rigid omnibus AI statute.",
        "why_it_matters": "Explains how MeitY's national AI principles, DPDP data-protection rules, and RBI's RAAI Guidance fit together without duplicating licensing.",
        "in_60_seconds": {
            "headline": "India regulates AI through existing laws (DPDP + IT Act) and sector regulators like RBI rather than a single standalone AI Act.",
            "points": [
                "Establishes a techno-legal approach combining statutory rules, consent architecture, and technical guardrails.",
                "Places sector-specific oversight squarely with regulators like RBI for banking and SEBI for capital markets.",
                "Requires clear accountability for deepfakes, synthetic voice fraud, bias, and customer data leakage."
            ]
        },
        "key_numbers": [
            {"label": "Approach", "value": "Techno-legal", "note": "Law + technical guardrails + sector regulators"},
            {"label": "Bank regulator", "value": "RBI primacy", "note": "RBI RAAI & MRM govern bank AI deployments"}
        ],
        "sections": [
            {
                "id": "sector-alignment",
                "title": "How MeitY Guidelines Interact with RBI & DPDP",
                "level": "Basic",
                "ref": "Governance Architecture",
                "lead": "Banks do not wait for a separate national AI Act; existing IT Act, DPDP Act, and RBI guidance already apply in full.",
                "bullets": [
                    {"label": "Data protection", "text": "Personal data used in AI training or customer chatbots must comply with DPDP Act 2023 consent and breach notification rules."},
                    {"label": "Deepfake & voice fraud", "text": "Banks must harden voice-based authentication and V-CIP (Video KYC) against synthetic AI spoofing."}
                ]
            }
        ],
        "supervisory_checklist": [
            {"item": "Verify Video KYC (V-CIP) and call-centre authentication include liveness checks against AI deepfake and voice-cloning attacks.", "ask_who": "CISO / Digital Banking Head"}
        ],
        "challenges": [
            {"title": "Multi-regulator overlap", "detail": "An AI-related customer data breach can trigger parallel compliance under RBI CSITE, CERT-In, and the Data Protection Board under DPDP."}
        ],
        "related_sources": [
            {"title": "MeitY Official Portal", "url": "https://www.meity.gov.in/"},
            {"title": "The Digital Personal Data Protection Act, 2023 (PDF)", "url": "https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf"}
        ]
    }
]

payload = {"version": 1, "updated_at_ist": now_ist, "briefs": briefs}
raw = json.dumps(payload, indent=2, ensure_ascii=False)
assert "—" not in raw and "–" not in raw, "Found em/en dash!"

with open("briefs/extended-briefs.json", "w", encoding="utf-8") as f:
    f.write(raw + "\n")

# Wire brief_id into catalog.json for all 13 newly briefed docs
with open("catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)

brief_ids = {b["id"] for b in briefs}
wired = 0
for doc in catalog["documents"]:
    if doc["id"] in brief_ids and not doc.get("brief_id"):
        doc["brief_id"] = doc["id"]
        wired += 1

catalog["updated_at"] = now_ist
with open("catalog.json", "w", encoding="utf-8") as f:
    f.write(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n")

print(f"Wrote {len(briefs)} extended deep briefs and wired {wired} docs in catalog.json")
