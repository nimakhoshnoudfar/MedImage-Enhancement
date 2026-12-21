# MedImage-Enhancement — Architecture Overview

**Status:** Initial architecture proposal  
**Version:** 0.1.0  
**Scope:** Research and engineering foundation; not a clinically validated medical device.

## 1. Product objective

MedImage-Enhancement is an open-source toolkit for medical-image enhancement and restoration. Its initial scope includes image denoising, contrast enhancement, artifact assessment/removal, restoration, and super-resolution research across CT, MRI, PET, SPECT, X-ray, ultrasound, mammography, OCT, and microscopy.

The project must not claim to diagnose disease or improve diagnostic accuracy unless supported by appropriately designed clinical evidence and the applicable regulatory pathway.

## 2. Architectural principles

1. **Zero mandatory spend:** no paid API, subscription, hosted GPU, or commercial service is required for core development or execution.
2. **Provider independence:** processing algorithms must not depend on a specific cloud vendor or GPU provider.
3. **CPU-first operability:** core workflows must run on CPU; GPU acceleration is optional.
4. **Privacy by default:** identifiable patient data must not be sent to public cloud providers.
5. **Reproducibility:** every processing run records algorithm, parameters, software versions, input provenance, and output metadata.
6. **Medical-image integrity:** preserve geometry and relevant metadata; transformations must be explicit and testable.
7. **Evidence before claims:** performance claims require modality-appropriate datasets, baselines, metrics, and documented limitations.

## 3. Logical components

- **Core domain:** image volumes, series, geometry, metadata, validation, and processing contracts.
- **Algorithm registry:** classical and learning-based algorithms exposed through a consistent interface.
- **Execution engine:** runs jobs locally on CPU or on an available accelerator.
- **Provider manager:** discovers configured execution options and selects an eligible backend.
- **Job manager:** tracks job state, checkpoints, retries, cancellation, and resumability.
- **I/O layer:** format readers/writers, beginning with carefully validated DICOM and common research formats.
- **Quality evaluation:** modality-appropriate metrics, visual review artifacts, and regression tests.
- **Privacy and audit layer:** data classification, local-only defaults, redaction checks, and run records.

## 4. Execution model

The core engine accepts a provider-neutral job specification. A backend advertises capabilities such as supported device types, memory requirements, supported frameworks, and availability. The scheduler may select only a backend that satisfies the job's declared requirements.

Initial execution tiers:

1. Local CPU — required baseline and fallback.
2. Local GPU — optional, when compatible hardware and drivers are available.
3. User-initiated notebook execution — optional free-tier GPU environments such as Kaggle or Google Colab, subject to their current quotas and terms.
4. Other free research compute — optional adapters only after their terms, privacy properties, and availability are reviewed.

Notebook platforms are not assumed to provide stable, always-on worker APIs. Initial integrations may export a reproducible notebook/job bundle and import results; unattended automatic failover is out of scope until a provider offers a supported interface.

## 5. Data and metadata flow

Input -> validation -> data classification -> preprocessing -> algorithm -> postprocessing -> quality checks -> output + provenance record.

The pipeline must:
- retain original inputs unchanged;
- record all transformations;
- validate dimensions, spacing, orientation, and relevant DICOM metadata;
- avoid silently changing patient/study identifiers;
- make lossy operations explicit;
- provide a clear failure if metadata cannot be safely preserved.

## 6. Initial implementation boundaries

The first software milestone should deliver:
- a Python package skeleton;
- typed processing and provider interfaces;
- a CPU execution backend;
- a deterministic example algorithm suitable for tests;
- a job manifest and local checkpoint format;
- privacy classification defaults;
- automated unit tests and basic CI.

Cloud integrations and deep-learning models are subsequent milestones, not prerequisites for a functioning core.

## 7. Non-goals for the initial milestone

- Clinical diagnosis or triage.
- Claims of regulatory clearance or certification.
- Guaranteed compatibility with every scanner/vendor.
- Guaranteed free, unlimited, or uninterrupted GPU access.
- Uploading identifiable clinical data to public notebook or inference services.
- Automatic provider failover through unsupported browser/session automation.

## 8. Acceptance criteria

The architecture milestone is accepted when:
- core tests pass without GPU or cloud credentials;
- a sample job can run on CPU and produce a provenance record;
- a job can be interrupted and resumed from a validated checkpoint;
- provider selection is capability-based rather than vendor-hardcoded;
- privacy rules reject public-cloud execution for data classified as identifiable;
- documentation clearly distinguishes verified support from planned integrations.
