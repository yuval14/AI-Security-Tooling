# Release validation report - v1.0

Review date: 2026-12-26.

## Results

| Check | Result |
|---|---|
| Master catalog and stable control IDs, 23 columns | Preserved |
| Total controls / domains | 224 / 19 |
| Mandatory / recommended / critical (priority overlaps levels) | 213 / 11 / 121 |
| Exact duplicated requirement text | 0 |
| Umbrella controls excluded from duplicate weight | 8 |
| Direct verification coverage | 224 of 224 |
| Verification cases | 130 |
| Threat / knowledge / proof control-to-test reciprocal gaps | 0 |
| Proof obligations | 20 |
| Illustrative attack vectors / threat scenarios | 10 / 32 |
| Sources | 120 |
| Source access | 97 directly readable, 14 original access limited and metadata/alternate corroborated, 9 supplementary sources |
| Excel formulas / regression assertions | 1902 / 47 |
| Internal source hyperlinks | 488 clickable external references |
| Open XML ZIP integrity / workbook reopen | Passed |
| Formula errors in stored outcomes | 0 |
| Workbook and worksheet protection | None |
| Baseline vendor results | All unassessed; no approval |
| Formal demonstration | 192 states, 45 modeled forbidden-effect baseline witnesses, 3 benign witnesses, 7 negative certificates rejected |

The formula regression assertions include evidence and whitespace rejection, N/A scope approval, unrun and unevidenced verification, malformed ratings, attempted control classification downgrade, proof evidence/rationale gate, zero-day/unknown/stale risk handling, independent release hold and comparable risk reduction. See formula_tests.json for exact tests and expected/actual outcomes. The workbook was recalculated and reopened with an independent Excel file parser; a native desktop Excel instance was not available. All 20 sheets were rendered and visually reviewed through representative ranges; no claim of full visual inspection of every scrolled cell is made.

## Final release peer-review findings

| ID | Finding | Disposition |
|---|---|---|
| PR-01 | Position-based references can misassociate controls, tests or proof state if master tables are reordered | Added expected ID and uniqueness checks with fail-closed states. Filter without sorting/inserting/deleting source rows. Export a separate copy for sorting. Tested ID mismatch and recovery. |
| PR-02 | Synthetic fixtures could look release-eligible | DEMO issue ID or DEMO ONLY reference always produces HOLD - SYNTHETIC EXAMPLE; verified otherwise-ready synthetic and real-shaped test records. |
| PR-03 | Malformed risk inputs can generate formula errors | Added error-handling that routes malformed input to review and blocks release. |
| PR-04 | Dashboard relies on reported OPEN counts | Final gate requires exact expected inventories and complete allowed control, verification and proof states. Missing/invalid states cannot substitute for acceptance. |
| PR-05 | Release metadata and reproducibility require alignment | Author and version set in visible headers and core file metadata, citation metadata reconciled, public package and digest regenerated. |
| PR-06 | Evidence strength varies by source and no product has been verified | Source register retains direct/alternate access limitation; all vendor/control/PoC/proof statuses remain unassessed. No product assurance claim. |

All 47 regression assertions passed in the local spreadsheet calculation engine. The phase-specific condition guards are intentional: they enforce required evidence, valid approvals, exact IDs and release prerequisites. No native desktop Excel runtime was available. All original worksheet cell styles, tables, validations, merge ranges and panes were preserved; affected views were rendered again.

## EOL/EOS scope clarification (same release version 1.0)

The prior workbook addressed EOL constraints but did not explicitly require independently verified prevention across all in-scope unsupported assets. VP-OT-07 is now Mandatory / Critical, with exact-build and path testing, applicable no-agent/no-reboot alternatives, safe rollback and permanent replacement/retirement planning. VP-GOV-08, VP-DIS-02, VP-DIS-10, VP-RUN-10 and VP-RISK-05 align inventory/coverage/lifecycle and risk decisions. E14, E25, E53, E60, E76 and E122 were strengthened; T19/T20, seven illustrative attack-path records, protocol coverage, metrics, risk policy and vendor evidence criteria were aligned. The EOL/EOS support-status triage is an explicit manual risk-review requirement; the existing risk calculator formulas and inputs remain unchanged. No additional controls, test IDs, formal proof claims or sources were added.

The update preserved all 1902 original formulas, stable IDs, worksheet layout, styles and protections-off baseline. Affected views were rendered and reviewed, the file reopened, and 47 calculation regression assertions passed, including EOL gate, missing evidence, independent verification and classification downgrade checks. Formula checks validate evidence-field logic, not the actual authenticity or effectiveness of submitted evidence. Native desktop Excel and vendor lab testing were not available.

## Residual limitations and readiness

Prepared as the first public release under the destination repository's existing Responsible Cybersecurity Use License. Recheck the 14 limited-access sources before relying on detailed scholarly or normative claims. Some requirements are intentionally architecture-specific; scope must be configured and authorized. No field assessment, product lab trial, real patch formal verification, quantitative local risk calibration is implied. The demonstrator tests an abstract model, not a vendor implementation. Entries in proof/PoC sheets remain open or not run; the release gate remains open.

This is an internal peer-style quality review, not independent external academic peer review.
