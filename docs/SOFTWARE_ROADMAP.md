# Superatom software roadmap

## Mission

Superatom is maintained as a standalone computational software tool. Its purpose is to make numerical calculations for the continuum spherical hard-wall topological-insulator (TI) model usable, reproducible, testable, and callable by other software.

The maintained package is `superatom-ti-toolkit`, imported in Python as `superatom_ti`, with the primary command-line interface `superatom-ti`. The earlier `spherical-ti` command remains as a compatibility alias.

## Explicit project boundary

**In scope**
- Packaging, installation, wheels, source distributions, and release automation.
- A stable, documented Python API and command-line interface.
- Structured JSON inputs/outputs and reproducible calculation metadata.
- Input validation, useful error messages, numerical regression tests, and CI.
- Examples, user documentation, performance and memory improvements.
- Interoperability with QALC or other software after the standalone interface is stable.

**Out of scope**
- New physics-discovery projects or conjecture hunting.
- Expanding the historical research programme to pursue a new physical mechanism.
- Novelty claims, paper-first milestones, or claims of material-specific predictions.
- Treating finite-grid numerical diagnostics as mathematical certification.

The old research log and research scripts remain available as archived provenance. They are not the active development roadmap and are not required to use the software.

## Release path

### 0.13.0 — standalone productization
- Clear package identity and metadata.
- Primary `superatom-ti` command with the legacy alias retained.
- Tool-first README and user guide.
- Runnable Python quick-start example.
- CI builds and installs a wheel, then checks the installed CLI and API.
- Historical research status explicitly marked as archived.

### 0.14.0 — researcher workflow foundation
- Configuration-driven multi-calculation studies with versioned JSON input and output.
- SHA-256 fingerprints, runtime version metadata, and explicit unit labels.
- Per-calculation model overrides for parameter sweeps.
- Finite-difference eigensystem output with documented basis order and discrete normalization.
- JSON Schemas, runnable study and plotting examples, and CI coverage.

### 0.14.x — interface hardening
- Document every public API function and its return schema.
- Define stable, versioned JSON result conventions.
- Improve configuration-file and batch-run workflows without adding mandatory dependencies.
- Expand tests for invalid inputs, numerical edge cases, and every public CLI command.

### 0.15.x — integration readiness
- Stabilize model, calculation, and result interfaces.
- Add a narrow adapter boundary for external computational frameworks.
- Keep the standalone package independently installable and testable.
- Treat QALC integration as an optional consumer of Superatom, not as a replacement for its standalone interface.

### 1.0.0 — stable standalone release
A 1.0.0 release should require:
- A clean installation from a built wheel and source distribution in a fresh environment.
- Explicitly supported Python versions and dependency bounds.
- Complete API and CLI documentation with working examples.
- Automated tests for the supported public interface.
- Reproducible result metadata and clearly documented units/conventions.
- CI coverage for package build, installation, unit tests, and numerical regression checks.
- A documented compatibility policy for the public API and JSON output.

No release date is promised by this roadmap. A version number should advance only when its stated software checks are actually complete.

## Current scientific scope

The software currently implements the ideal continuum spherical hard-wall TI model. It does not implement the separate spherical-jellium/SOC model preserved in the historical archive. Numerical scans, finite-difference comparisons, and sampled contour diagnostics retain the limitations described in the user guide; software development will not relabel them as certified results.
