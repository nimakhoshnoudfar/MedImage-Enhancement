# IMG-001 — Medical Image Integrity and DICOM Handling Checklist

**Version:** 0.1.0  
**Status:** Engineering checklist; DICOM conformance not claimed

## 1. Scope

This checklist applies when implementing image I/O, transformations, and export. Support for a file extension or successful parsing does not establish full DICOM conformance or interoperability with every vendor.

## 2. Input validation

- [ ] Detect format from validated file content where possible, not filename alone.
- [ ] Enforce file-size, dimension, frame-count, and decompression limits.
- [ ] Reject malformed, truncated, unsupported, or inconsistent inputs safely.
- [ ] Record transfer syntax, photometric interpretation, bit depth, signedness, and pixel representation when applicable.
- [ ] Validate required metadata before processing; do not silently invent missing geometry.
- [ ] Handle multi-frame and multi-series relationships explicitly.
- [ ] Keep source files immutable.

## 3. Geometry and quantitative integrity

- [ ] Preserve rows/columns, voxel spacing, orientation, origin, and frame-of-reference relationships where applicable.
- [ ] Record any resampling, reorientation, cropping, padding, registration, or interpolation.
- [ ] Validate affine transforms and coordinate conventions with synthetic fixtures.
- [ ] Preserve modality-specific rescale slope/intercept or equivalent intensity mapping where applicable.
- [ ] Document clipping, normalization, windowing, bit-depth conversion, and lossy compression.
- [ ] Confirm output dimensions and geometry against expected transformation.
- [ ] Test round-trip behavior and quantify any non-reversible change.

## 4. DICOM metadata and identity

- [ ] Distinguish patient/study/series/instance identifiers from non-identifying technical metadata.
- [ ] Never silently copy identifiers into a different patient/study context.
- [ ] Do not claim de-identification solely because selected tags were removed.
- [ ] Inspect private tags, free-text fields, overlays, structured reports, filenames, and burned-in pixel annotations.
- [ ] Preserve required provenance and derivation information without exposing unnecessary identifiers.
- [ ] Define UID generation/remapping rules before creating derived DICOM objects.
- [ ] Verify consistency of references between derived instances and source series.

## 5. Output and display

- [ ] Write to a separate output location; never overwrite source by default.
- [ ] Mark derived/processed images and record algorithm/version/parameters.
- [ ] Make original image available for comparison.
- [ ] Display warnings for unsupported metadata, geometry changes, or lossy operations.
- [ ] Avoid presenting enhanced images as original acquisition data.
- [ ] Validate output with independent tools where feasible.

## 6. Security and robustness

- [ ] Treat image files as untrusted input.
- [ ] Keep parsing libraries updated and audit known vulnerabilities.
- [ ] Avoid unsafe deserialization of untrusted model/checkpoint files.
- [ ] Apply resource limits and isolate risky parsing where feasible.
- [ ] Fuzz parsers and test malformed headers, decompression bombs, and unexpected dimensions.
- [ ] Ensure temporary files and logs do not expose patient data.

## 7. Verification fixtures

Use synthetic images with known dimensions, orientation, spacing, intensity values, multi-frame relationships, and intentionally malformed metadata. Public datasets may be used only after DATA-001 review. Tests should include identity round-trip, known transforms, edge cases, invalid input, and metadata comparison.

## 8. DICOM conformance boundary

A future DICOM Conformance Statement must be based on the implemented service classes, roles, transfer syntaxes, options, and tested behavior. Do not publish a conformance claim until the exact implementation has been assessed and the statement is complete.