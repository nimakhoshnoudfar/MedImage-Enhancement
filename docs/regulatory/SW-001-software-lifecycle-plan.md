# SW-001 — Software Lifecycle Plan

Version: 0.1.0 | Status: Draft framework | Reference: IEC 62304; applicability/edition to be confirmed

## 1. Scope
Controlled lifecycle activities for source code, algorithms, model artifacts, provider adapters, data I/O, and release packages. This plan does not assert IEC 62304 conformity or assign a software safety class.

## 2. Lifecycle evidence
| Activity | Required evidence |
|---|---|
| Planning | Lifecycle plan, roles, tools, development standards |
| Requirements | Unique IDs, rationale, acceptance criteria, traceability |
| Architecture | Component boundaries, data flows, interfaces, safety controls |
| Detailed design | Algorithm specs, parameter constraints, error handling |
| Implementation | Reviewed changes, coding standards, version control |
| Verification | Unit/integration/system test protocols and results |
| Integration | Interface compatibility and build records |
| Release | Approved checklist, version, known anomalies |
| Maintenance | Issue triage, impact analysis, patches, regression tests |
| Configuration | Source/model/dependency/configuration baselines |
| Problem resolution | Defect reports, root cause, corrective action |

## 3. Configuration items
Track application source, each algorithm, model architecture and weight checksum, preprocessing/postprocessing, third-party libraries, runtime, dataset/annotation provenance, build/test environment, and execution provider.

Model weights are controlled software artifacts even when sourced externally.

## 4. Safety classification
Do not assign a formal IEC 62304 software safety class now. Once intended purpose and system-level risk are established, document classification rationale and apply corresponding lifecycle controls.

## 5. Requirement identifiers
Use stable IDs: SYS (system), SW (software), SEC (security), PRIV (privacy), IMG (image integrity), ALG (algorithm), VER (verification). Each requirement must be measurable, testable, unique, and linked to source and evidence.

## 6. Release gates
Block release when required tests fail or are unjustifiably skipped; critical/high safety or security issues remain unassessed; dependency/model provenance is unknown; privacy/image-integrity controls regress; limitations are omitted; or claims exceed evidence.

## 7. Tooling
GitHub issues, pull requests, CI, code scanning, dependency auditing, SBOM generation, and automated tests can support the process. Tool use alone does not establish compliance.