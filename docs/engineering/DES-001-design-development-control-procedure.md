# DES-001 — Design and Development Control Procedure

**Version:** 0.1.0  
**Status:** Draft operating procedure  
**Owner:** Nima Khoshnoudfar (individual project owner)

## 1. Purpose

Define proportionate design and development controls for a one-person open-source medical-image research software project. This procedure is a working quality-system document, not evidence of ISO 13485 certification or regulatory conformity.

## 2. Roles and independence

The project owner may perform product ownership, development, verification coordination, release management, and document control. Combining roles does not create independent verification. For safety-significant changes, obtain an external technically competent review where feasible and record reviewer identity, scope, limitations, and conflicts. Never describe self-review as independent review.

## 3. Lifecycle gates

| Gate | Required inputs | Exit evidence |
|---|---|---|
| G0 — Concept | User problem, research purpose, intended-use boundary | Approved concept record; prohibited claims identified |
| G1 — Requirements | SRS, use context, constraints, hazards | Baseline requirements and traceability |
| G2 — Architecture/design | Architecture, interfaces, data flow, threat considerations | Design review and unresolved-decision list |
| G3 — Implementation | Approved change, code, dependency/model provenance | Review record, static checks, unit tests |
| G4 — Verification | Test plan, test fixtures, expected results | Reproducible test report; deviations recorded |
| G5 — Validation | Defined users, use environment, intended purpose | Research workflow validation; clinical validation not implied |
| G6 — Release | Risk review, known issues, license inventory, SBOM, docs | Release checklist and signed/tagged release decision |
| G7 — Maintenance | Issues, vulnerabilities, changes, user feedback | Impact assessment, corrective action, updated records |

A gate may be skipped only with a documented rationale and owner approval. A skipped gate must not be represented as completed.

## 4. Design inputs

Inputs include:
- approved intended purpose and claims boundary;
- SRS requirements and acceptance criteria;
- modality, anatomy, acquisition, format, and user assumptions;
- image integrity and metadata requirements;
- privacy classification and execution constraints;
- applicable hazards, cybersecurity threats, and usability needs;
- legal, license, and third-party terms;
- CPU-first and zero-mandatory-cost constraints.

Ambiguous, conflicting, or unverifiable inputs must be clarified or marked TBD before implementation.

## 5. Design outputs

Outputs include architecture and interface definitions, source code, configuration, data schemas, algorithm specifications, user documentation, test procedures, risk controls, provenance format, and release artifacts. Each output must be traceable to its inputs and reviewed for completeness.

## 6. Reviews and verification

For each material change, record:
- change ID and rationale;
- affected requirements, modules, algorithms, data, and users;
- risk and cybersecurity impact;
- backward-compatibility and migration impact;
- test scope and results;
- reviewer and review limitations;
- unresolved defects and release disposition.

Code review does not replace verification. Passing unit tests does not establish clinical performance.

## 7. Design changes

Changes to intended purpose, clinical claims, algorithm output, image geometry, pixel representation, metadata handling, data export, remote providers, model weights, dependencies, or supported modality/format require documented impact assessment. Emergency security fixes may use an expedited path, but retrospective review and evidence must be recorded.

## 8. Configuration and release control

Every release should identify source commit, package version, Python/runtime constraints, direct and transitive dependencies, model and dataset identifiers, build/test results, SBOM, license inventory, and known limitations. Release artifacts must be reproducible to the extent practical. Do not publish a release if required provenance is missing or unresolved high-risk defects remain.

## 9. Records

Controlled records include requirements, architecture decisions, risk register, traceability matrix, verification results, review records, supplier/model/dataset assessments, security advisories, release checklists, and corrective actions. Records must not contain patient-identifying information or secrets.

## 10. Current limitations

This procedure is not a complete ISO 13485 QMS, does not establish conformity to IEC 62304, and does not replace jurisdiction-specific regulatory assessment. It is an initial process scaffold to be refined as product scope and intended purpose mature.