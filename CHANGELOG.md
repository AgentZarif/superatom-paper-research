# Changelog

## 0.14.0 — Researcher workflow development

- Added a versioned configuration-driven study runner with named calculations.
- Added a SHA-256 configuration fingerprint and runtime/software provenance.
- Added researcher-supplied unit metadata; no automatic conversion is performed.
- Added per-calculation model overrides for explicit parameter sweeps.
- Added finite-difference eigensystem output with documented radial basis ordering and discrete normalization.
- Added machine-readable input and result schemas, examples, and CI integration.
- Scientific solvers retain their existing numerical limitations; workflow orchestration does not certify scans or discretization errors.

## 0.13.0 — Standalone tool productization

- Introduced the `superatom-ti` CLI and package identity.
- Retained the `spherical-ti` command as a compatibility alias.
- Added tool-focused documentation, example, wheel and source-distribution CI checks.
