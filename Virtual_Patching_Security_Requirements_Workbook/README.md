# Virtual Patching Security Requirements Workbook v1.0

**Author:** Yuval Sinay  
**Version:** 1.0  
**Date:** 26.12.2026

Vendor-neutral requirements and evaluation framework for temporary exploit-specific virtual patching (VP) and related compensating controls. It is designed for procurement, laboratory evaluation and evidence-based operational adoption. A virtual patch does not remove the underlying defect; retain independent permanent-remediation and replacement workflows.

## Download

- [Excel workbook](./Virtual_Patching_Security_Requirements_Workbook_v1.0.xlsx)
- [Complete release package](./Virtual_Patching_Security_Requirements_v1.0_GitHub_Package.zip)

## End-of-life (EOL) and end-of-security-support (EOS) coverage

The existing mandatory control VP-OT-07 is Critical and applies to all in-scope unsupported IT, OT/ICS, IoT, embedded, networking, application and virtual/cloud assets. Require exact-build and attack-path prevention evidence, benign workload continuity, and no-agent/no-reboot alternatives and offline recovery where applicable. Unsupported, partial, detection-only and unknown protection remain gaps, not N/A. Record vendor lifecycle and extended support evidence, reassess risk after lifecycle changes, report EOL coverage separately, and maintain approved expiry and permanent upgrade/replacement/retirement paths. E14 and related verification cases define the required laboratory evidence; no vendor is deemed compliant without testing.

## Contents

- `Virtual_Patching_Security_Requirements_Workbook_v1.0.xlsx`: editable master workbook, 20 sheets, 224 controls, 19 domains, 130 verification cases, 20 proof obligations and 120 references.
- `requirements.csv`, `sources.csv`, `control_traceability.csv`, `attack_vectors.csv`, `proof_obligations.csv`, `verification_cases.csv`, `risk_examples.csv`, `source_review.csv`: searchable snapshots; the workbook is the authoritative interactive assessment.
- `proof_demo/`: self-contained finite abstract-model theorem, certificate generator, independent checker, certificate and verification output.
- `METHODOLOGY.md`, `VALIDATION_REPORT.md`, `CHANGELOG.md`, `CITATION.cff`, `qa_summary.json`, `formula_tests.json`, `SHA256SUMS`: evidence boundaries, reproducibility and release metadata.

## Evaluate a candidate

1. Copy the workbook for each candidate; establish deployment profiles (web/API, runtime/host/cloud, OT/embedded/legacy, AI, proof-required), asset inventory and permitted test environment.
2. Use the Requirements sheet; assess scope and applicability by control. Mandatory means mandatory within applicable scope. Enter evidence/rationale, owner, review date and review/approval reference. N/A requires an approved scope rationale, not a risk acceptance or unsupported feature.
3. Execute the independent verification cases and record actual outcomes, tester/date, artifacts and approved N/A rationale. Link relevant proof obligations to independently replayable certificates, exact targets and models. Never treat descriptive claims, empirical testing, bounded checking outside its domain, or an inferred taxonomy association as a formal proof.
4. Review Attack Vector Matrix with actual topology and trusted observations. The sample attack paths are illustrative, not measured customer topology. Master, trace, PoC and proof tables use a fixed ID order for deterministic cross-reference checks: use filters, not sorting/inserting/deleting rows. Sort separate CSV exports.
5. Record issue-asset-path risk decisions in Risk Prioritization. Use CVSS severity, dated EPSS, local exploitation, KEV, SSVC, VEX, reachability and business/safety context. P0-P3 are author-proposed action categories. Unknowns escalate to review, and release eligibility is independent of urgency. EPSS is global probability over 30 days, not local risk. Synthetic DEMO rows always hold release; only verified real issue IDs and evidence may enter the release workflow. A zero-day or unavailable data item requires an independently governed manual decision; missing values never authorize automatic release.
6. Use Dashboard and candidate A Vendor Scorecard; B/C are comparison only, and each must have its own fully assessed copy to establish eligibility. A score and mechanical evidence fields do not independently validate the evidence or authorize production deployment.

## Reproduce the demonstration

With Python 3 (standard library only):

```sh
cd proof_demo
python3 model.py
python3 verify.py
```

The model is a deliberately finite abstract authorization guard, not a real product or a CVE exploit. It establishes defined properties on 192 Boolean/path states, not real-world comprehensive exploit prevention. All product/workbook PoC outcomes and proof evidence are deliberately unassessed.

## License and responsible use

Copyright (c) 2026 Yuval Sinay. The repository [Responsible Cybersecurity Use License](../LICENSE) controls use; a copy is included in the portable package as [LICENSE](./LICENSE). Third-party sources remain subject to their own terms. Use is limited to lawful, ethical, authorized, defensive and protective purposes. Test in a controlled laboratory with documented authorization, independent validation and safety safeguards. No product endorsement, assurance certification or institutional approval is implied.

This release contains public references, synthetic examples, and a bounded abstract proof demonstration. No vendor has been empirically evaluated or ranked on the basis of public claims. See [VALIDATION_REPORT.md](./VALIDATION_REPORT.md) for review findings, regression tests and remaining limitations.
