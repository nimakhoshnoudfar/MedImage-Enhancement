# MedImage-Enhancement

Open-source foundations for medical image enhancement and restoration research.

The project aims to support denoising, contrast enhancement, artifact assessment and removal, restoration, and super-resolution research across CT, MRI, PET, SPECT, X-ray, ultrasound, mammography, OCT, and microscopy.

> **Research software notice:** This project is not a clinically validated medical device. It does not claim to diagnose disease or improve diagnostic accuracy. Modality, format, and scanner support must be established through documented testing.

## Project principles

- **Zero mandatory spend:** no paid API, subscription, cloud GPU, or commercial service is required for the core workflow.
- **CPU-first:** the initial execution backend runs without a GPU or cloud credentials.
- **Provider-independent:** optional accelerators integrate through stable interfaces.
- **Privacy by default:** identifiable, de-identified, and unknown medical-image data are blocked from public remote execution by default.
- **Reproducibility:** processing parameters, software versions, and output provenance should be recorded.
- **Evidence-based claims:** performance claims require modality-specific validation.

A zero-mandatory-cost architecture does not guarantee unlimited free GPU capacity. Third-party free tiers may be limited, unavailable, or changed. CPU execution remains the required fallback.

## Python compatibility

- **Primary development and CI target:** latest stable Python 3.15 release.
- **Compatibility range:** Python 3.11 and newer, subject to the versions tested in CI.
- The CI matrix tests Python 3.15, 3.14, 3.13, 3.12, and 3.11.

The Python 3.15 series is the latest stable series at the time of this update. Use the latest available 3.15 patch release rather than pinning an older patch version.

## Current implementation

- provider-neutral algorithm and execution contracts;
- local CPU backend;
- execution engine that enforces data-classification policy before running a provider;
- local job manifest and checkpoint store with atomic writes;
- CPU-only unit tests and CI workflow.

The IdentityAlgorithm is a pipeline test fixture. It passes input through unchanged and is not an image-enhancement method.

## Quick start

Requires Python 3.11 or newer. For the primary development target, use the latest stable Python 3.15 release.

Create and activate a virtual environment.

**Windows PowerShell**
```powershell
py -3.15 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**
```bash
python3.15 -m venv .venv
source .venv/bin/activate
```

Install the package and development tools, then run tests:

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
```

## Documentation

- [Architecture overview](docs/architecture/overview.md)
- [Free-first compute policy](docs/architecture/free-first-compute.md)
- [Medical image data handling](docs/privacy/data-handling.md)
- [Phase 0 roadmap](docs/roadmap/phase-0-foundation.md)

## Planned modalities

CT · MRI · PET · SPECT · X-ray · Ultrasound · Mammography · OCT · Microscopy

Listing a modality does not imply that it is already supported. Each format, vendor, and acquisition configuration requires explicit testing.

## Licensing

The repository license has not yet been selected. Third-party dependency, dataset, pretrained-weight, vendor-SDK, and sample-image licenses must be reviewed independently before distribution or commercial use.
