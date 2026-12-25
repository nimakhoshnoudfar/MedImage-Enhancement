# RISK-002 — Risk Evaluation Criteria and Image-Enhancement Hazards

**Version:** 0.1.0  
**Status:** Provisional research-stage criteria; owner review required  
**Related record:** RISK-001 risk management plan

## 1. Scope

This document provides an initial hazard taxonomy and provisional evaluation method for research software. It is not a completed risk analysis, clinical risk-benefit determination, or evidence of ISO 14971 conformity.

## 2. Risk estimation

For preliminary engineering triage, use a 5 × 5 matrix:

- Severity (S): 1 negligible, 2 minor, 3 moderate, 4 major, 5 catastrophic.
- Probability (P): 1 remote, 2 unlikely, 3 possible, 4 likely, 5 frequent.
- Initial score: S × P.

Provisional bands:
- 1–4: low; document and monitor.
- 5–9: moderate; define proportionate controls and verify.
- 10–16: high; do not release affected function until mitigated and reviewed.
- 17–25: critical; block release and escalate.

These numeric bands are project triage aids only. They are not universal regulatory thresholds. Severity definitions, probability evidence, acceptability policy, and residual-risk rules require formal owner approval and may need revision for a future medical-device intended purpose. A low score does not override a credible catastrophic hazard.

## 3. Image-enhancement hazard catalogue

| Hazard ID | Hazardous situation / foreseeable sequence | Potential harm | Example controls | Verification evidence |
|---|---|---|---|---|
| HZ-IMG-01 | Algorithm suppresses a real lesion or subtle finding | Delayed/missed diagnosis if misused clinically | Research-only boundary; retain original; side-by-side display; artifact evaluation | Phantom and curated test cases; reader study only in future clinical phase |
| HZ-IMG-02 | Algorithm creates or exaggerates structures | False interpretation or unnecessary intervention | No clinical claims; synthetic/phantom tests; provenance; conspicuous experimental labeling | Known-ground-truth fixtures; hallucination/artifact review |
| HZ-IMG-03 | Geometry, orientation, spacing, or frame linkage changes silently | Incorrect localization or measurement | Geometry invariants; explicit transform metadata; fail-closed validation | Geometry round-trip tests |
| HZ-IMG-04 | Metadata mismatch associates output with wrong study/patient | Wrong-patient or wrong-study use | Preserve source; controlled identifiers; no silent metadata rewriting | Metadata consistency tests |
| HZ-IMG-05 | Intensity scaling, clipping, or bit-depth conversion changes quantitative meaning | Incorrect measurement or comparison | Explicit transforms; modality-specific rules; record scaling | Numeric reference tests |
| HZ-PRV-01 | Identifiable data reaches an unapproved remote service | Privacy breach and legal harm | Local-first; remote allowlist; classification gate; explicit export manifest | Negative tests and provider configuration audit |
| HZ-SEC-01 | Malicious or malformed image exploits parser | Code execution, data loss, or service compromise | Minimal parsers; dependency updates; sandboxing; file limits; fuzz tests | Security tests and dependency audit |
| HZ-JOB-01 | Corrupt checkpoint or invalid resume produces wrong output | Data integrity failure | Versioned checkpoint; checksum; atomic writes; resume validation | Corruption and compatibility tests |
| HZ-UX-01 | User mistakes experimental output for original or validated result | Misuse and inappropriate reliance | Persistent labels; separate outputs; warnings; original-image access | Usability inspection and task testing |
| HZ-MOD-01 | Model is used outside validated modality/scanner/protocol | Unreliable output | Explicit compatibility matrix; out-of-domain warning; no universal claims | Stratified external tests |

## 4. Control hierarchy

Prefer, in order:
1. Inherent design measures that eliminate or reduce the hazard.
2. Protective measures in software, workflow, and access controls.
3. Information for safety, warnings, and training.

Warnings alone are weak controls where a design-level prevention is feasible.

## 5. Residual risk

For each hazard, record initial severity/probability, controls, verification evidence, residual estimate, rationale, owner, and review date in the risk register. If a control is not implemented or not verified, do not mark the risk as controlled. Record uncertainty and missing evidence explicitly.

## 6. Image-specific evaluation

For each algorithm/modality, evaluate:
- signal and noise behavior;
- preservation of small and low-contrast structures;
- creation/removal of edges or texture;
- spatial resolution and geometric fidelity;
- quantitative intensity fidelity where applicable;
- behavior under motion, metal, low-dose, low-count, and other relevant artifacts;
- out-of-distribution inputs and failure detection;
- subgroup and scanner/protocol variation.

Metrics such as PSNR, SSIM, RMSE, or task-specific metrics are not sufficient alone and must not be treated as proof of clinical safety or benefit.

## 7. Approval and review

The project owner must approve the criteria before they are used as controlled acceptance thresholds. Reassess whenever intended purpose, target users, modality, algorithm class, deployment, or regulatory status changes.