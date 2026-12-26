# Release validation report - v1.0

Review date: 2026-12-26.

## Results

| Check | Result |
|---|---|
| Master catalog and stable control IDs, 23 columns | Preserved |
| Total controls / domains | 224 / 19 |
| Mandatory / recommended / critical (priority overlaps levels) | 213 / 11 / 123 |
| Exact duplicated requirement text | 0 |
| Umbrella controls excluded from duplicate weight | 8 |
| Direct verification coverage | 224 of 224 |
| Verification cases | 130 |
| Threat / knowledge / proof control-to-test reciprocal gaps | 0 |
| Proof obligations | 20 |
| Illustrative attack vectors / threat scenarios | 10 / 32 |
| Sources | 124 |
| Source access | Per-source status in Source Review; targeted final rechecks, prior access limitations retained |
| Excel formulas / regression assertions | 1902 / 98 |
| Internal source hyperlinks | 518 clickable external references (21 incident links) |
| Open XML ZIP integrity / workbook reopen | Passed |
| Formula errors in stored outcomes | 0 |
| Workbook and worksheet protection | None |
| Baseline vendor results | All unassessed; no approval |
| Formal demonstration | 192 states, 45 modeled forbidden-effect baseline witnesses, 3 benign witnesses, 7 negative certificates rejected |

The formula regression assertions include evidence and whitespace rejection, N/A scope approval, unrun and unevidenced verification, malformed ratings, attempted control classification downgrade, proof evidence/rationale gate, zero-day/unknown/stale risk handling, independent release hold and comparable risk reduction. See formula_tests.json for exact tests and expected/actual outcomes. The workbook was recalculated and reopened with an independent Excel file parser; a native desktop Excel instance was not available. All baseline sheets were rendered and visually reviewed through representative ranges; no claim of full visual inspection of every scrolled cell is made.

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

## Pre-CVE and security control protection clarification (same release 1.0)

VP-DIS-08 and VP-SEC-11 became Critical without adding IDs or duplicate scoring. VP-ENG-03 requires prevention independently verified on a no-CVE/no-fix fixture, not mere registration or detection. VP-SEC-11 requires prevention of vulnerabilities in security controls themselves including their operating systems, firmware, drivers and management/data planes, not merely more filtering rules. E58, E64, E98 and related tests cover stable identities, verified prevention, independent trust, continuity, rollback and disclosure. T02 and T15, proof applicability, risk policy, metrics and attack-vector mapping were aligned.

The Incident Evidence tab contains nine records from public sources (including two phases of one campaign and one prospective report). The review distinguishes observed exploitation, documented temporary mitigation, pre-CVE assignment, pre-public-disclosure and hypothetical preventive controls. No retrospective product efficacy is asserted. All mapped control IDs have reciprocal direct verification coverage; incident references are separate from the 120 catalog references.

There are still 224 controls, 130 verification cases and 20 proof obligations. The 1902 formulas retain their original positions; 60 cells in Risk Prioritization were intentionally modified. All 75 calculation regression assertions passed, including P0/P1 review without public scores, invalid score rejection, synthetic gating, missing approval/proof/regression rejection and independent security control verification. Formula tests check evidence-field logic on synthetic inputs; they do not establish proof authenticity, vendor capability or actual security outcomes. The workbook was reopened and affected ranges rendered; native desktop Excel and vendor lab testing were unavailable.

## Final technical peer review (current v1.0)

The earlier EOL and pre-CVE sections above record historical validation checkpoints. The current final review supersedes those counts: 121 catalog references, 13 incident evidence rows in 12 groups, 511 source hyperlinks, 1902 formula positions, 90 intentionally changed formula cells relative to the immediately preceding workbook, 98 successful regression assertions. Added explicit trust inputs, duplicate canonical risk tuple holds and a documented public-CVE/feeds-pending route. All control IDs and formal obligation IDs remain unchanged, with no physical product testing implied. See [FINAL_PEER_REVIEW.md](./FINAL_PEER_REVIEW.md) for findings, dispositions and qualifications.

## Firmware/runtime defense follow-up (2026-12-27, unchanged v1.0)

The follow-up preserves all 224 controls, 130 PoCs and 20 formal proof obligations; adds no new control/test IDs or formulas. Explicit EDR/XDR product boundaries and scoped runtime-integrity/firmware controls and PoC evidence were clarified. Three distinct reference records and one unverified candidate were appended (124 catalog sources, 25 candidates, 518 hyperlinks). All 1902 formula positions, expressions and recalculated baseline results are identical. The 98 existing synthetic regression assertions passed again. Affected ranges rendered; workbook reopened with all protections disabled. No independent vendor testing or native desktop Excel execution. Earlier counts describe historical checkpoints.

## Residual limitations and readiness

Prepared as the first public release under the destination repository's existing Responsible Cybersecurity Use License. Recheck the 14 limited-access sources before relying on detailed scholarly or normative claims. Some requirements are intentionally architecture-specific; scope must be configured and authorized. No field assessment, product lab trial, real patch formal verification, quantitative local risk calibration is implied. The demonstrator tests an abstract model, not a vendor implementation. Entries in proof/PoC sheets remain open or not run; the release gate remains open.

This is an internal peer-style quality review, not independent external academic peer review.
