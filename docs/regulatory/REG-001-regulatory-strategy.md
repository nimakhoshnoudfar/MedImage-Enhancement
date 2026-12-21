# REG-001 — Regulatory Strategy

Version: 0.1.0 | Status: Draft; classification unresolved | Review date: 2026-12-21

## 1. Objective
Establish a staged, multi-jurisdiction pathway for a research release first and a separately controlled clinical/commercial product later.

## 1A. Ownership and manufacturer model
The project owner is **Nima Khoshnoudfar (نیما خوشنودفر), acting as an individual/natural person**. No company is declared as the project owner or manufacturer. See MAN-001.

Under EU MDR Article 2(30), a manufacturer may be a natural or legal person. Incorporation is therefore not inherently required by that definition. This does not remove manufacturer obligations if the individual markets a medical device under their name or trademark. Repository ownership alone does not establish legal-manufacturer status.

The country of legal establishment remains OPEN. Do not infer it from temporary location data. Business/tax registration requirements are separate from MDR's natural-person definition and must be checked under the law of the confirmed country.

## 2. Product concept
MedImage-Enhancement is a software toolkit for medical-image enhancement and restoration: denoising, contrast transformation, artifact assessment/removal, restoration, and super-resolution. Candidate modalities include CT, MRI, PET, SPECT, X-ray, ultrasound, mammography, OCT, and microscopy. Each algorithm, model, modality, input/output format, and intended use requires separate assessment.

## 3. Staged release strategy

### Stage A — Research and engineering release
- Identify the release as research/engineering software.
- Make no diagnostic, screening, triage, treatment-planning, or clinical-decision claims.
- Do not provide labeling or instructions implying suitability for patient care.
- Use synthetic, public, or appropriately authorized data for demonstrations and CI.
- Preserve original inputs and make transformations reproducible and inspectable.
- Publish limitations and modality-specific evaluation results.
- Obtain institutional/legal review before human-subject research or handling identifiable data.

A research disclaimer does not override the actual intended purpose or applicable law.

### Stage B — Clinical product definition
Before clinical development claims are finalized:
1. Freeze a specific intended purpose and user population.
2. Define exact functions, modalities, image types, and clinical workflow.
3. Identify whether outputs support visualization, interpretation, diagnosis, treatment planning, or monitoring.
4. Confirm whether Nima Khoshnoudfar will act as legal manufacturer in their individual capacity; identify other economic-operator roles as applicable.
5. Determine qualification and classification for each jurisdiction.
6. Establish applicable QMS and design/development controls.
7. Define clinical evidence and performance acceptance criteria.
8. Complete conformity assessment and required registrations before market placement.

## 4. Jurisdiction workstreams

### European Union / EEA
Assess Regulation (EU) 2017/745 (MDR), current MDCG software qualification/classification guidance including MDCG 2019-11 Rev.1 (June 2025), Rule 11 where relevant, class, conformity-assessment route, Notified Body involvement, clinical evaluation, PMS/PMCF, UDI/EUDAMED, and economic-operator obligations. Assess GDPR and EU AI Act separately. Do not infer classification before intended purpose is fixed.

### United States
Assess each software function under the FD&C Act and current FDA device-software policies. Image acquisition, processing, or analysis may constitute a device function; do not assume a clinical decision-support exclusion applies. Determine classification and whether 510(k), De Novo, PMA, or another route applies. Assess QMSR, registration/listing, labeling, cybersecurity, and postmarket obligations.

### United Kingdom
Assess UK Medical Devices Regulations 2002, as amended, and current MHRA software/AI guidance. Determine Great Britain and Northern Ireland routes separately, including classification, registration, UK Responsible Person where applicable, recognition arrangements for CE-marked products, UKCA requirements, and post-market obligations.

### Other markets
Create a country-specific assessment before distribution. Candidate jurisdictions include Canada, Australia, and Japan. No authorization should be assumed to transfer automatically between markets.

## 5. Standards strategy
Use STD-001 as a living applicability assessment. Candidate standards include ISO 13485, ISO 14971, IEC 62304, IEC 62366-1, IEC 82304-1, and IEC 81001-5-1. Confirm edition, scope, harmonized/designated status, and applicability for each jurisdiction. A standard is not automatically mandatory merely because it appears in this list.

## 6. Open regulatory decisions
- Legal manufacturer model: individual/natural person (Nima Khoshnoudfar) stated by owner; actual legal-manufacturer status depends on future product and marketing model.
- Country of legal establishment: open; owner confirmation required.
- Research-release boundary and wording: proposed; owner approval required.
- Clinical intended purpose: open.
- EU qualification/class and conformity route: open.
- US device status/class/pathway: open.
- UK status/class/pathway: open.
- EU AI Act applicability: open.
- QMS scope and certification strategy: open.
- Clinical evidence strategy: open.

## 7. Release prohibitions
Do not claim CE/UKCA marking, FDA clearance/approval/authorization, MHRA approval, ISO certification, or clinical validation without the corresponding completed assessment and valid evidence. Do not imply regulator endorsement or use regulator logos.

## 8. Official sources
See STD-001. Recheck source status before each formal regulatory decision or submission.