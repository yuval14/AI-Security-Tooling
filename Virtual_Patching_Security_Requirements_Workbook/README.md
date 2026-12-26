# Virtual Patching Security Requirements Workbook v1.0

**Author:** Yuval Sinay  
**Version:** 1.0  
**Date:** 26.12.2026

Vendor-neutral requirements and evaluation framework for temporary exploit-specific virtual patching (VP) and related compensating controls. It is designed for procurement, laboratory evaluation and evidence-based operational adoption. A virtual patch does not remove the underlying defect; retain independent permanent-remediation and replacement workflows.

## Download

The Excel workbook is all a practitioner needs to start an evaluation. The full ZIP includes the workbook, documentation, source exports, verification records, and the reproducible abstract proof demonstration in the same directory layout.

- [Excel workbook](./Virtual_Patching_Security_Requirements_Workbook_v1.0.xlsx)
- [Complete release package](./Virtual_Patching_Security_Requirements_v1.0_GitHub_Package.zip)
- [Supporting materials](./supporting_materials/): source CSVs, methodology, peer review, validation, proof demonstration, citation and checksums.

## End-of-life (EOL) and end-of-security-support (EOS) coverage

The existing mandatory control VP-OT-07 is Critical and applies to all in-scope unsupported IT, OT/ICS, IoT, embedded, networking, application and virtual/cloud assets. Require exact-build and attack-path prevention evidence, benign workload continuity, and no-agent/no-reboot alternatives and offline recovery where applicable. Unsupported, partial, detection-only and unknown protection remain gaps, not N/A. Record vendor lifecycle and extended support evidence, reassess risk after lifecycle changes, report EOL coverage separately, and maintain approved expiry and permanent upgrade/replacement/retirement paths. E14 and related verification cases define the required laboratory evidence; no vendor is deemed compliant without testing.

## Pre-CVE / zero-day and protection of security controls themselves

VP-DIS-08 and VP-SEC-11 are Mandatory / Critical. VP-ENG-03 requires scoped, independently verified prevention without a public CVE, vendor signature or vendor fix. Stable internal IDs, protected disclosure and later alias reconciliation preserve the evidence. Risk Policy defines a documented pre-CVE assessment path without fabricated CVSS, EPSS or KEV scores. Local evidence and explicit authorization supplement absent feeds; all prevention, proof, rollback and safety gates still apply. No automatic deployment is authorized.

Security products themselves are protected assets, including WAF, firewalls, VPN, IDS/IPS, EDR/XDR agents, sensors, collectors and management components, and virtual-patching platforms, and their OS, firmware, drivers and management/data planes. This requirement is not satisfied merely by improving their filtering functionality. Where target trust may fail, require independently trusted enforcement and independently verified prevention, normal security functions, failover and rollback. Unsupported or unverified coverage remains an explicit gap.

Incident Evidence maps 13 2026 records in 12 distinct incident/context groups (including two phases of one PeopleSoft campaign and one prospective AI-assisted threat report) to controls, verification cases and candidate defensive approaches. These are documented evidence and conditional counterfactuals, not proof that any particular VP product would have prevented a real attack.

## Final technical peer review (v1.0)

The final review hardens the trust boundary for security-control targets, including the VP platform itself. An untrusted target needs independently verified enforcement; an intact target may use separately checked host correction. Compromised or unknown enforcement, missing independent reviewer/evidence and duplicate canonical issue-asset-path tuples hold release. Pre-CVE and public-CVE/feeds-pending pathways explicitly distinguish exploitation, CVE assignment, public disclosure and fix availability. No urgency or evidence-field score authorizes automatic release. See [FINAL_PEER_REVIEW.md](./supporting_materials/FINAL_PEER_REVIEW.md) for the eight implemented findings, remaining limitations and test results.

## Firmware and embedded runtime defense

VP-SEC-11 explicitly covers EDR/XDR sensor, agent, collector, management and authorized backend boundaries, not just filtering functions. VP-RUN-04, VP-OT-05 and VP-TEL-03 distinguish prevention before a forbidden effect from post-boot integrity detection, conditional authorized closed-source firmware integration, exact-build/ISA binding, signing/secure boot, safe recovery, attestation freshness, forensic context and SOC reporting. E07, E14, E98 and E99 specify independent laboratory validation. Red Balloon Security Symbiote/AESOP is an adjacent candidate (SRC-122, vendor claims); Cui and Stolfo (2011, SRC-123) and NIST SP 800-193 (SRC-124) provide scoped research/engineering context. Neither product claims, runtime alerts nor attestation establish exploit-specific VP or formal proof. No hardware-dependent universal capability or customer deployment is asserted.

## Contents

- `Virtual_Patching_Security_Requirements_Workbook_v1.0.xlsx`: editable master workbook, 21 sheets, 224 controls, 19 domains, 130 verification cases, 20 proof obligations and 124 catalog references and 13 incident-evidence records with primary-source links.
- In [supporting_materials/](./supporting_materials/): `requirements.csv`, `sources.csv`, `control_traceability.csv`, `attack_vectors.csv`, `proof_obligations.csv`, `verification_cases.csv`, `risk_examples.csv`, `source_review.csv`, `incident_evidence.csv`: searchable snapshots; the workbook is the authoritative interactive assessment.
- [supporting_materials/proof_demo/](./supporting_materials/proof_demo/): self-contained finite abstract-model theorem, certificate generator, independent checker, certificate and verification output.
- In supporting_materials/: `METHODOLOGY.md`, `FINAL_PEER_REVIEW.md`, `VALIDATION_REPORT.md`, `CHANGELOG.md`, `CITATION.cff`, `qa_summary.json`, `formula_tests.json`, `SHA256SUMS`: evidence boundaries, reproducibility and release metadata.

## Evaluate a candidate

1. Copy the workbook for each candidate; establish deployment profiles (web/API, runtime/host/cloud, OT/embedded/legacy, AI, proof-required), asset inventory and permitted test environment.
2. Use the Requirements sheet; assess scope and applicability by control. Mandatory means mandatory within applicable scope. Enter evidence/rationale, owner, review date and review/approval reference. N/A requires an approved scope rationale, not a risk acceptance or unsupported feature.
3. Execute the independent verification cases and record actual outcomes, tester/date, artifacts and approved N/A rationale. Link relevant proof obligations to independently replayable certificates, exact targets and models. Never treat descriptive claims, empirical testing, bounded checking outside its domain, or an inferred taxonomy association as a formal proof.
4. Review Attack Vector Matrix with actual topology and trusted observations. The sample attack paths are illustrative, not measured customer topology. Master, trace, PoC and proof tables use a fixed ID order for deterministic cross-reference checks: use filters, not sorting/inserting/deleting rows. Sort separate CSV exports.
5. Record issue-asset-path risk decisions in Risk Prioritization. Use CVSS severity, dated EPSS, local exploitation, KEV, SSVC, VEX, reachability and business/safety context. P0-P3 are author-proposed action categories. Unknowns escalate to review, and release eligibility is independent of urgency. EPSS is global probability over 30 days, not local risk. Synthetic DEMO rows always hold release; only verified real issue IDs and evidence may enter the release workflow. For documented pre-CVE cases follow Risk Policy; absence of public data alone never authorizes release. Missing ordinary data remains under review.
6. Use Dashboard and candidate A Vendor Scorecard; B/C are comparison only, and each must have its own fully assessed copy to establish eligibility. A score and mechanical evidence fields do not independently validate the evidence or authorize production deployment.

## Reproduce the demonstration

With Python 3 (standard library only):

```sh
cd supporting_materials/proof_demo
python3 model.py
python3 verify.py
```

The model is a deliberately finite abstract authorization guard, not a real product or a CVE exploit. It establishes defined properties on 192 Boolean/path states, not real-world comprehensive exploit prevention. All product/workbook PoC outcomes and proof evidence are deliberately unassessed.

## Verify package integrity

From the project directory (or extracted ZIP root), run:

```sh
sha256sum -c supporting_materials/SHA256SUMS
```

The manifest covers all included files except itself; the ZIP is an archive of the same files.

## License and responsible use

Copyright (c) 2026 Yuval Sinay. The repository [Responsible Cybersecurity Use License](../LICENSE) controls use; a copy is included in the portable package as [LICENSE](./supporting_materials/LICENSE). Third-party sources remain subject to their own terms. Use is limited to lawful, ethical, authorized, defensive and protective purposes. Test in a controlled laboratory with documented authorization, independent validation and safety safeguards. No product endorsement, assurance certification or institutional approval is implied.

This release contains public references, synthetic examples, and a bounded abstract proof demonstration. No vendor has been empirically evaluated or ranked on the basis of public claims. See [VALIDATION_REPORT.md](./supporting_materials/VALIDATION_REPORT.md) for review findings, regression tests and remaining limitations.
