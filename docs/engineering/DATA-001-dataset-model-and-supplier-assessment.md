# DATA-001 — Dataset, Model, and Supplier Assessment

**Version:** 0.1.0  
**Status:** Mandatory intake checklist; no dataset or model is pre-approved

## 1. Purpose

Ensure that datasets, pretrained weights, code, libraries, and external services are evaluated before use, redistribution, training, benchmarking, or deployment. Availability for download does not imply permission for every use.

## 2. Dataset intake checklist

For every dataset, record:
- canonical name, version, source URL, access date, and maintainer;
- license and exact permitted activities (access, research, commercial use, modification, redistribution);
- copyright, database rights, attribution, share-alike, and redistribution restrictions;
- consent, ethics approval, data-use agreement, and governance conditions where applicable;
- modality, anatomy, acquisition protocol, scanner/vendor, population, and sample characteristics;
- patient-level versus image-level split and leakage prevention;
- de-identification method and residual re-identification risks;
- annotations, reference standard, provenance, and known label limitations;
- checksum, file format, and integrity validation;
- retention, deletion, and access-control requirements.

Do not place restricted datasets, credentials, or patient data in the public repository. If rights or privacy status are unclear, mark the dataset **NOT APPROVED** and do not use or redistribute it.

## 3. Model and weight intake checklist

Record:
- model name, architecture, version, authors, source, and publication;
- code license and weight license separately;
- intended task, modality, anatomy, scanner/protocol domain, and exclusions;
- training dataset provenance and known limitations;
- preprocessing, normalization, input shape, output range, and postprocessing;
- training/evaluation split and leakage assessment where known;
- safety concerns such as hallucination, suppression, oversmoothing, and domain shift;
- dependency/runtime requirements, hardware needs, and model checksum;
- commercial-use, redistribution, derivative-work, and attribution restrictions;
- model card or equivalent documentation and validation evidence.

A permissive source-code license does not automatically grant rights to model weights or training data.

## 4. Software supplier/dependency assessment

For each direct dependency and material transitive dependency, record:
- package name, pinned/resolved version, source repository, maintainer;
- license and notice obligations;
- known vulnerabilities and last audit date;
- maintenance activity and release cadence;
- supported Python/platform versions;
- binary/native code and build provenance;
- data collection, telemetry, network access, and optional services;
- replacement/exit strategy and impact if abandoned.

Prefer minimal, actively maintained dependencies. Run vulnerability and license audits in CI or release checks. Record exceptions and remediation dates.

## 5. External compute/provider assessment

Before enabling a provider, document:
- current free-tier conditions and whether payment method is required;
- quotas, session limits, queue behavior, and service availability;
- terms governing uploaded data, retention, logging, training, and deletion;
- geographic processing/storage and subprocessors where known;
- supported hardware/runtime and reproducibility limits;
- whether unattended use is officially supported;
- explicit confirmation that no paid fallback or automatic billing is possible.

A temporary trial or promotional credit is not a zero-cost guarantee. If terms cannot be verified, provider status is **UNVERIFIED** and remote execution remains disabled.

## 6. Approval states

- **NOT REVIEWED:** no assessment completed.
- **UNDER REVIEW:** evidence collection in progress; use prohibited for release-critical workflows.
- **APPROVED WITH CONDITIONS:** only named uses and versions are permitted.
- **APPROVED:** documented scope and rights verified.
- **REJECTED:** prohibited or unacceptable risk.
- **EXPIRED/REASSESSMENT REQUIRED:** license, terms, version, or security status changed.

Approval applies only to the exact version and scope assessed. Reassess on license/terms changes, major version updates, new intended use, new data type, or newly disclosed vulnerability.

## 7. Public repository rules

Publish provenance and license notices where redistribution is allowed. Do not commit gated datasets, credentials, personal data, unlicensed weights, or proprietary standards text. Keep a machine-readable inventory and include applicable third-party notices with releases.