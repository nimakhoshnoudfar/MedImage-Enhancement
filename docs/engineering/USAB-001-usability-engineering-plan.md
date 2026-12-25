# USAB-001 — Usability Engineering Plan

**Version:** 0.1.0  
**Status:** Research-stage plan; no usability validation claimed

## 1. Purpose and scope

Plan usability work for researchers and developers using the toolkit to inspect, process, compare, and export medical images. This document is not a completed IEC 62366-1 usability engineering file and does not establish suitability for clinical users or clinical workflows.

## 2. Initial user profiles

- Researcher: understands image modality and research data governance.
- Developer: understands Python environments, algorithms, and file handling.
- Technical evaluator: compares algorithm behavior and quality metrics.

Clinical radiologists, technologists, and other healthcare professionals are not included as intended clinical users in the current research-stage purpose. If this changes, user profiles and use environments must be reassessed.

## 3. Critical tasks

1. Identify the source image and its modality/format.
2. Confirm data classification before selecting execution backend.
3. Select algorithm and parameters within documented supported ranges.
4. Distinguish original, intermediate, and processed outputs.
5. Review warnings, failures, and quality checks.
6. Export results without overwriting original files.
7. Reproduce a run from its manifest and provenance record.

## 4. Foreseeable use errors

- Sending identifiable or unknown data to a remote provider.
- Treating enhanced output as equivalent to original acquisition data.
- Misreading orientation, spacing, or intensity units.
- Applying an algorithm outside its supported modality/protocol.
- Ignoring warnings or interpreting missing metadata as valid defaults.
- Overwriting original data or associating output with the wrong study.
- Treating a metric score as proof of clinical usefulness.

## 5. User-interface and documentation controls

- Clearly label outputs as experimental/research outputs.
- Keep original and processed images separately accessible.
- Display modality, dimensions, spacing, orientation, and relevant warnings.
- Make remote execution opt-in and show exact files and classification before export.
- Block remote execution for prohibited classifications.
- Explain algorithm limitations and supported input domain.
- Provide actionable error messages and safe recovery guidance.
- Avoid color-only status communication; provide text labels.

## 6. Evaluation approach

At the research stage, conduct expert inspection, task-based walkthroughs, and formative usability sessions with representative research users. Record participant profile (without unnecessary personal data), task, observed error, severity rationale, completion, assistance, and resulting design change. Do not claim clinical usability validation from developer self-testing.

## 7. Acceptance and records

A usability issue is resolved only when the design change and retest evidence are recorded. Maintain use scenarios, task analysis, foreseeable-use-error list, formative evaluation notes, and traceability to requirements and risks.

## 8. Future clinical phase

Before clinical deployment, define clinical users, training, environment, workflow integration, critical tasks, use-related hazards, summative evaluation strategy, and applicable regulatory expectations. This requires a separate approved intended purpose and risk analysis.