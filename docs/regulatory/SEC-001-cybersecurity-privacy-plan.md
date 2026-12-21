# SEC-001 — Cybersecurity and Privacy Plan

Version: 0.1.0 | Status: Draft

## 1. Objectives
Protect image confidentiality, integrity, availability, provenance, and safe processing. Treat medical images and associated metadata as sensitive by default.

## 2. Data classification and execution
- PUBLIC: remote processing may be considered after license and integrity checks.
- SYNTHETIC: remote processing may be considered after checking for real patient information.
- DE-IDENTIFIED: restricted until de-identification quality, residual risk, lawful basis, and provider terms are reviewed.
- IDENTIFIABLE: local or institution-approved environment only.
- UNKNOWN: block remote processing.

Initial free-first policy permits remote execution only for PUBLIC and SYNTHETIC data. Do not upload patient data to public notebooks or hosted APIs by default.

## 3. Minimum controls
Least privilege; secure secret handling; no credentials or patient identifiers in logs/manifests/issues/commits; safe input and path validation; dependency review; SBOM; model-weight integrity; explicit consent before export; threat modeling; reproducible tests; vulnerability disclosure; backup/recovery and incident response.

## 4. Image-specific privacy
Review DICOM metadata, private attributes, UIDs, dates/times, filenames, directory names, overlays, structured reports, and burned-in pixel text. Metadata scrubbing alone does not guarantee anonymization. DICOM confidentiality profiles do not remove all pixel-level or contextual re-identification risks.

## 5. Vulnerability management
Record affected component/version, exploitability, exposure, patient/data/safety impact, severity rationale, mitigation, owner, due date, verification, and disclosure status. Assess findings in context; scanner scores alone are not risk decisions.

## 6. Privacy impact assessment
Before real-world personal/health-data processing, identify controller/processor roles, purpose, lawful basis, data categories, recipients, transfers, retention, rights, safeguards, and whether a DPIA is legally required. This checklist does not establish GDPR compliance.

## 7. Incident response
Document intake, containment, evidence preservation, impact assessment, notification decision, remediation, recovery, and lessons learned. Determine legal notification deadlines for the actual roles, jurisdiction, and incident.

## 8. Release gate
Do not enable remote transfer until classification, destination, provider terms, security controls, user confirmation, and applicable legal basis have been reviewed and recorded.