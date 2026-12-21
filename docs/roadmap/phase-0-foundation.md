# Phase 0 — Engineering Foundation

**Status:** Planned  
**Exit condition:** A reproducible CPU-only pipeline with testable provider and privacy contracts.

## Work packages

### P0.1 — Repository and package foundation
- [ ] Define package name, supported Python versions, and dependency policy.
- [ ] Add source layout, test layout, formatting, linting, and type-check configuration.
- [ ] Add contribution, security-reporting, and citation guidance.
- [ ] Select and document the source-code license after reviewing dependency and model licensing.

### P0.2 — Domain contracts
- [ ] Define image-volume and metadata abstractions.
- [ ] Define processing algorithm protocol.
- [ ] Define provider capability and execution interfaces.
- [ ] Define job manifest schema and versioning rules.

### P0.3 — CPU reference pipeline
- [ ] Implement a minimal deterministic CPU algorithm.
- [ ] Add input validation and explicit parameter validation.
- [ ] Preserve geometry and metadata in the supported test format.
- [ ] Produce a provenance record for every completed job.

### P0.4 — Job lifecycle
- [ ] Implement queued, running, completed, failed, cancelled, and interrupted states.
- [ ] Implement atomic checkpoint writes and resume validation.
- [ ] Add safe retry rules and prevent duplicate output corruption.

### P0.5 — Privacy gate
- [ ] Define data classifications.
- [ ] Block public-cloud execution for identifiable or unknown data.
- [ ] Add export manifest and explicit confirmation boundary.
- [ ] Ensure logs and manifests do not contain direct identifiers or credentials.

### P0.6 — Quality and CI
- [ ] Add unit and integration tests that run on CPU.
- [ ] Add dependency and license inventory.
- [ ] Add reproducible test fixtures using synthetic or properly licensed public data.
- [ ] Add CI that does not require paid services or GPU hardware.

## Definition of done

Phase 0 is complete only when the CPU-only path is independently usable, the core contracts are covered by tests, privacy restrictions are enforced in code (not documentation alone), and the build can be reproduced without paid credentials or infrastructure.

## Explicitly deferred

- Production cloud workers.
- Automatic background failover between third-party notebook sessions.
- Clinical deployment claims.
- Scanner-wide compatibility claims.
- Training or hosting large models as a required workflow.
