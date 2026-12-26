# Privacy and Medical Image Data Handling

**Status:** Mandatory engineering policy

## 1. Default classification

All medical images and associated metadata are treated as sensitive by default. DICOM headers, burned-in annotations, overlays, filenames, directory structures, and derived reports may contain identifying information even when pixel data appears anonymous.

## 2. Execution rules

- Identifiable or potentially identifiable data must remain in a user-controlled local or institution-approved environment.
- Public cloud notebooks and public hosted APIs must not receive identifiable patient data.
- Remote execution is permitted only for data explicitly classified as PUBLIC or SYNTHETIC, and only when the applicable dataset and provider terms permit the intended use.
- IDENTIFIABLE, DE-IDENTIFIED, and UNKNOWN data classifications are blocked from all remote execution under the current project policy.
- De-identification must not be represented as guaranteed merely because common DICOM tags were removed; DE-IDENTIFIED remains blocked from remote execution under the current policy.
- Users must be warned that burned-in text and indirect identifiers may remain in image pixels or metadata.

## 3. Data minimization

The system should transmit only the minimum files and metadata needed for a permitted job. It must not upload complete studies by default. Cloud export should require an explicit user action and a preflight validation report.

## 4. Local processing and temporary data

- Original input files remain unchanged.
- Temporary files are stored in a clearly identified workspace.
- Temporary cloud artifacts are removed when the provider supports deletion, but the application must not promise deletion from provider backups or logs unless documented by that provider.
- Secrets and access tokens must never be written to job manifests, logs, notebooks, or repository files.

## 5. Audit and provenance

Each run should record:
- a non-identifying job ID;
- input file hashes (not patient identifiers);
- data classification;
- selected backend and execution mode;
- algorithm and parameter versions;
- software environment;
- timestamps and status;
- output hashes and validation results.

Logs must avoid patient names, dates of birth, medical record numbers, accession numbers, and raw DICOM headers.

## 6. Cloud export gate

Before a cloud job is created, the application must:
1. identify the data classification;
2. require an allowed classification for the selected provider;
3. inspect available metadata and flag likely identifiers;
4. warn about burned-in annotations and residual identification risk;
5. show exactly which files will be exported;
6. require explicit confirmation.

If classification is unknown or validation fails, cloud export is blocked. The application must also reject IDENTIFIABLE and DE-IDENTIFIED classifications, regardless of claimed tag removal or other de-identification steps.

## 7. Regulatory and security boundary

This policy is an engineering baseline, not a certification, legal opinion, or guarantee of compliance with HIPAA, GDPR, or other laws. Deployment in clinical or institutional environments requires a jurisdiction-specific privacy, security, and regulatory assessment.
