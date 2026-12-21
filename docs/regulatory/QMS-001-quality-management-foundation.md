# QMS-001 — Quality Management Foundation

Version: 0.1.0 | Status: Initial framework; not an ISO 13485-certified QMS | Review date: 2026-12-21

## 1. Scope
Minimum quality-management processes for transition from an open-source research toolkit toward a potential medical-device software product. The currently stated project owner is Nima Khoshnoudfar acting as an individual/natural person; no company is declared. See MAN-001.

This document does not assert ISO 13485 conformity or certification. If the individual becomes the legal manufacturer, QMS responsibilities attach to the applicable manufacturer and must be implemented at a scale appropriate to the product and legal requirements. A one-person operation does not remove applicable obligations. Certification is a separate question from whether a QMS must be implemented.

## 2. Quality principles
For a one-person project, roles may be combined only where appropriate, but competence, review independence limitations, approvals, and objective evidence must be documented. Use external competent reviewers for decisions that require independence or clinical/regulatory expertise.
Safety and image integrity take precedence over visual attractiveness. Requirements, risks, design decisions, tests, and releases must be traceable. Changes must be reviewed and verified. Evidence must be reproducible and retained. Nonconformities and vulnerabilities must be triaged. Suppliers, libraries, datasets, and model weights must be evaluated. Clinical claims require evidence and approval.

## 3. Required processes and records
| Process | Minimum controlled output |
|---|---|
| Document control | Register, version, owner, approval, history |
| Requirements | Unique IDs, rationale, acceptance criteria |
| Design/development | Plans, architecture, reviews, outputs |
| Risk management | Hazard log, controls, residual-risk review |
| Configuration management | Source, models, dependencies, build baseline |
| Verification/validation | Protocols, results, deviations |
| Supplier control | Dependency, model, dataset review |
| Nonconformity/CAPA | Issue, root cause, correction, effectiveness |
| Complaint handling | Intake and escalation procedure if applicable |
| Release management | Checklist, known anomalies, approval |
| Post-market monitoring | PMS and feedback plan for marketed product |
| Competence | Role and training records where required |

## 4. Document control
Every controlled document needs unique ID, title, version, status, owner, approver, effective/review date, scope, related records, and change history. Statuses: Draft, In Review, Approved, Obsolete. Drafts are not effective procedures. Approval must be recorded durably.

## 5. Design and change control
Assess changes to intended purpose, risk controls, algorithm/model/weights, input/output formats, modalities, cybersecurity, dependencies, data flows, and user workflow. Each change requires impact analysis, linked tests, updated risk records, and release notes. High-impact changes require formal review before release.

## 6. Records
Retention periods must be determined after applicable legal and contractual requirements are known. Do not invent a universal retention period. Protect records against unauthorized alteration and loss.

## 7. Open-source governance
Track source-code, dependency, dataset, and model licenses separately. Preserve required notices. Public download does not imply redistribution rights. Do not commit patient data, credentials, private keys, or restricted weights. Record provenance and checksums where redistribution is permitted.

## 8. Individual-owner operating model
Maintain a responsibility matrix even if one individual performs most activities. At minimum distinguish project owner, software developer, risk owner, quality/document controller, security reviewer, and clinical/regulatory reviewer. Where one person holds multiple roles, record the limitation and use independent external review where warranted. Do not invent signatures or approvals.

## 9. Certification boundary
ISO 13485 certification is an external assessment of a defined QMS scope. A natural person may be the manufacturer under applicable law, but repository documents alone do not constitute certification. Do not claim certification unless a valid certificate has been issued for the actual manufacturer and scope.