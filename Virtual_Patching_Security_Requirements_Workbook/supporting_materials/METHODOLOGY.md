# Review methodology and evidence boundaries

Date of review: 2026-12-26. This is a structured multilingual scoping review and independent internal quality review, not a registered systematic review, peer-reviewed publication or exhaustive all-language census. Searches combined local-language equivalents of virtual patching, hotpatching, exploit prevention, program repair, patch correctness, formal verification, vulnerability risk and patch management. Search languages included English, Simplified Chinese, Japanese, Korean, French, German, Russian, Turkish, Spanish, Portuguese, Arabic, Hebrew and Persian. Persian terms yielded no qualifying primary source in the reviewed corpus. Evidence availability and topical depth varied by language.

## Source selection and review

Prioritize formal specifications and primary publisher/author records, research publications, official government or CERT guidance, then public vendor documentation for descriptions only. Regional and older sources may provide context rather than direct normative authority. Use stable SRC IDs; source review distinguishes direct readable pages (97 carried forward), metadata/alternate corroboration with original direct-read limitations (14), and 9 supplementary primary sources. Do not equate readable web metadata or publisher abstract with complete text appraisal. The 14 limited-access sources require full-text verification before relying on specific clauses or scholarly conclusions. The Sources and Source Review sheets preserve URL, language, type, linkage, date and limitations.

Supplemental search themes: MITRE Attack Flow, NIST risk assessment, FIRST EPSS scope and CVSS AV, CSAF 2.1 Committee Specification, SPDX 3.0.1, SLSA 1.2, Korean KISA portal, German BSI patch/change guidance. Chinese, Japanese and other regional materials retained from the previous review are contextualized in the source register. Supplemental search results are not claims of equal coverage in every language.

Current edition distinctions:
- CSAF 2.1 CS01 (2026-11-09) is a Committee Specification, not an OASIS Standard. CSAF 2.0 remains separately cited.
- SPDX 3.0.1 and SLSA 1.2 version-specific schema and provenance references supplement the legacy editions.
- NIST SP 800-82 Rev. 4 initial public draft is non-final; Rev. 3 is separately referenced.
- Regional guidance supplies contextual practices, not VP-specific conformance.
- Public vendor content is not independently validated capability, product certification or proof.

## Requirement construction and traceability

Each control has a stable ID, source link, concrete validation method, applicability, level, and priority. Each is tied to at least one direct PoC/verification case. Additional control-level verification rows can be document inspection, controlled demonstrations or technical testing, not all exploit trials. For threat, knowledge and proof maps, listed tests jointly cover the listed controls at control level. This mechanical reciprocal linkage does not establish scenario-level prevention. Distinguish scenario-specific direct validation, mapping only, containment, prevention and formally established claims.

Umbrella controls remain in governance and scope gates but have no independent score. Detailed controls are scored once; separate overlapping objectives are explicitly distinguished. Exact duplicate requirement text is absent, but no lexical/semantic process can certify the complete absence of conceptual overlap. Risk-policy calculations and thresholds are author-proposed and must be validated for the local mission.

## Formal assurance

P01-P20 specify proof obligations and independent verification conditions rather than assertions that such proofs have been discharged. The finite abstract model in proof_demo proves stated properties through case analysis and exhaustive independent enumeration; it is not a mathematically verified compiler, checker, complete system model or product patch. An actual release requires evidence for exact deployed artifact, targets, assumptions and lineage, independent checking, regression, residual risk and authorized change management. A proof is not a substitute for coverage, safety, continuous monitoring or permanent remediation.
