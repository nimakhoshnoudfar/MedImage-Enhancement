# RISK-001 — Risk Management Plan

Version: 0.1.0 | Status: Draft | Reference framework: ISO 14971; edition/applicability to be confirmed

## 1. Purpose
Define a lifecycle risk process for medical-image enhancement software. This is a preliminary framework, not a completed risk analysis.

## 2. Responsibilities
Assign a risk lead, software/algorithm owner, cybersecurity reviewer, clinical imaging subject-matter reviewer, and independent reviewer for high-severity hazards where feasible. Record competence and independence limitations.

## 3. Lifecycle process
1. Define intended use, users, environment, and foreseeable misuse.
2. Identify hazards and hazardous situations.
3. Estimate risk using documented severity and probability scales.
4. Establish risk-acceptability criteria before evaluating individual risks.
5. Select and implement risk controls.
6. Verify each control.
7. Evaluate residual and overall residual risk.
8. Review post-release information and update the risk file.

A numeric score is not a substitute for clinical or engineering judgment.

## 4. Preliminary hazard prompts
| ID | Hazard scenario | Potential harm | Candidate controls/evidence |
|---|---|---|---|
| IMG-01 | Enhancement suppresses subtle lesion/finding | Missed finding if used clinically | Preserve original; paired review; task-based clinical validation |
| IMG-02 | Model creates plausible false structure | Incorrect interpretation | Hallucination testing; bounded claims; failure analysis |
| IMG-03 | Contrast transform changes quantitative values | Incorrect measurement | Preserve raw data; metadata/provenance; restrict quantitative use |
| IMG-04 | Geometry/orientation changes | Mislocalization | Geometry invariants and format-specific tests |
| IMG-05 | Wrong modality/model selected | Invalid output | Input validation and compatibility checks |
| IMG-06 | Scanner/protocol domain shift | Unreliable output | Supported-domain matrix and external validation |
| DATA-01 | Identifiers leak via metadata, pixels, filenames, logs, or cloud | Privacy breach | Local-first; classification gate; de-identification review |
| SEC-01 | Compromised dependency/model | Data compromise or unsafe output | Dependency review, hashes, SBOM, release integrity |
| JOB-01 | Interrupted job yields partial output | Misleading/corrupt image | Atomic writes, explicit completion state, integrity checks |
| UI-01 | Processed image mistaken for original | Incorrect reliance | Persistent processed label, comparison, provenance |

Probability, severity, acceptability, and residual-risk values remain unassigned until risk criteria and intended purpose are approved.

## 5. Controls and traceability
Prefer inherently safe design, then protective measures, then information for safety. Warnings must not be the only control for a design-related hazard. Link each control to hazard, requirement, implementation, verification result, residual-risk decision, and affected release.

## 6. Reassessment triggers
Reassess after changes to algorithms, weights, data, preprocessing, output formats, modalities, intended purpose, UI, dependencies, cloud providers, cybersecurity posture, or newly reported failures.

## 7. Open items
Approve intended purpose; establish risk scales and acceptability matrix; assign reviewers; complete algorithm/modality-specific analyses; define overall residual-risk sign-off.