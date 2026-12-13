# Inspection rules

Machine-readable inspection rules derived from the RBI Master Directions for Urban Co-operative Banks. Each
rule turns one or more paragraphs of a Direction into a test that can be run on what the bank gives the
inspection team (policies, CBS data dumps, registers, agreements, other compliance information), with an
outcome and an observation in inspection report language.

Status: draft. The KYC rulebook is the first one and is under review by the inspecting officer.

## Folders

```
inspection-rules/
  README.md                     this file
  tools/build.py                checks every rulebook and builds its readable files
  <risk-area>/
    <circular>/
      rulebook.yaml             the Direction (title, reference, date, amendments), outcomes, workflow, no-test paragraphs
      sources.yaml              evidence sources: database tables (CBS extracts and registers) or documents, with fields
      rules/NN-<chapter>.yaml   combined rules, one file per chapter
      scenarios.yaml            scenario-based rules that test two or more rules together
      trace.yaml                every sub-item of the Direction tagged to the rule step that tests it, or a no-test reason
      rulebook.md               built: the readable rulebook
      indent.csv                built: the indent, one row per field, database tables first, then documents
      coverage.csv              built: every unit of the Direction (down to sub-items, provisos, explanations) and its steps
```

Risk areas are top-level folders, for example `operational-risk/`. Each Direction gets a folder under its risk
area named after the circular, for example `operational-risk/kyc-master-directions/`.

| Risk area | Circulars |
| --- | --- |
| operational-risk | kyc-master-directions (R-KYC, S-KYC) |

## Indent: database first

Most evidence is called for as database extracts: one table per source (customer master, account master,
transactions, KYC updation log, notice log, alert register, debit hold register and so on), one row per record,
with the listed fields as columns. Registers are captured as tables too. Documents (policies, minutes, audit
reports, agreements, letters, formats) are called for only for what a bank does not keep in a database.

`indent.csv` has one row per field: capture (database or document), table, source, field, data type, the rules
that use it, the extract window, and two blank columns for the bank to fill: its own field name, and whether it
captures the field. A field the bank does not capture is tested from files or the physical register on a sample,
or the tests that depend on it are marked Not verified. New rules add fields to `sources.yaml`; the indent is
rebuilt from them.

## Rule IDs

- `R-<AREA>-nn` a combined rule. Paragraphs that are checked from the same evidence are grouped into one rule,
  but every requirement of every paragraph stays in the rule's test.
- `S-<AREA>-nn` a scenario-based rule. It joins two or more rules and tests them together on the same cases,
  for example overdue KYC by risk category together with the notices that had to be sent before and after the
  due date.

`<AREA>` is a short code for the Direction (KYC, and later for example CRAR, GOV, INV).

## What every rule holds

| Field | Meaning |
| --- | --- |
| id, title | Rule ID and a short name |
| paras | The exact paragraphs of the Direction, e.g. `41(1)`, `26(2)(xv)` |
| rule | The requirement in plain words, clear enough to test |
| applies_to | Which banks or activities it applies to; otherwise Not applicable |
| test_type | policy, data, register, system or process |
| sources | Evidence source IDs from `sources.yaml`, each with the fields the rule needs |
| period | The period of data needed (as on reference date, inspection period, last 4 quarters, last 2 years ...) |
| comparison | Optional: a comparison over time (against last inspection, last year) |
| test | The steps that find the exceptions |
| not_complied_if | What makes the outcome Not complied |
| observation | Observation text with blanks for counts and dates; it names the paragraph and the Direction with its date. Several variants where a rule can fail in different ways |

Scenarios hold the same fields, with `combines` (the rules joined), `question` and `steps` in place of `rule`
and `test`.

## From rule to observation

1. Rule run: the test is run on the evidence. Outcome Complied, Not complied, Not applicable or Not verified.
   There is no "partially complied".
2. Finding: every Not complied creates a finding with the rule ID, counts and the list of cases.
3. Validation (human in the loop): the inspector checks a sample of the cases and marks the finding Confirmed
   or Dropped, with a reason.
4. Observation: a Confirmed finding is written with the rule's observation template.

## Checks

```
python3 inspection-rules/tools/build.py
```

The script fails if a rule misses a required field, cites an unknown source or field, cites a paragraph that is
not in the Direction text, if a scenario joins fewer than two rules or an unknown rule, or if any paragraph or
first-level clause of the Direction (for example `24(3)`) is cited by no rule or scenario and is not listed under
`no_test` with a reason.

Where the folder has a `trace.yaml`, the script also breaks the Direction text into every unit: paragraph, clause,
sub-clause, item, proviso, explanation, illustration and table row (for example `26(2)(xv)`, `22(6)[proviso1](ii)`,
`41(3)(iv)[text1]`). Each unit must be tagged in `trace.yaml` with the rule or scenario steps that test it
(`R-KYC-27.5` is step 5 of R-KYC-27), as `lead-in` (text that only introduces its sub-items), or with
`no test: <reason>`. The build fails if any unit is untagged, if a tag names a step that does not exist, or if the
rule named does not cite that paragraph. coverage.csv then has one row per unit. When a Direction is amended, the
new units show up as untagged, so nothing new can slip through. Run it after every change and commit the rebuilt files.

The Direction texts are in `docs/text/` (KYC: `docs/text/13014.txt`).
