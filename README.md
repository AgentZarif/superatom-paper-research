# Superatom / spherical topological-insulator research archive

> **Import state (2026-12-11):** The private repository contains the original full-source ZIP and portable Git bundle at its root, together with the text bootstrap and subsequent research audits. The original source tree is preserved in those archives rather than fully expanded into ordinary tracked paths. Extract the ZIP into a separate directory before running the original tests; see docs/GITHUB_IMPORT.md.

This repository preserves the computational project superatom_topology_v2 and the subsequent audit work on its spherical topological-insulator (TI) model. The project contains two physically distinct studies:

1. A spherical-jellium model with phenomenological spin–orbit coupling (SOC), shell rearrangements, total-energy calculations, and SOC-profile comparisons.
2. A continuum spherical topological-insulator model with hard-wall confinement, radial spectra, finite-size scaling, and a lattice comparison.

They are kept together here because they arrived in one source archive, **not** because a physical connection between them has been established. Do not merge their conclusions without demonstrating such a connection.

## Repository layout

- code/ — text bootstrap for the exact and radial TI solvers. The tracked code/ti_exact.py includes the repeated-root repair in Audit 019.
- superatom-paper-research-full.zip — full working-tree source snapshot, including the original data, figures, tests, and logs.
- superatom-paper-research-full.bundle — portable Git history/source bundle.
- research_code/ and research_data/ — additional zero-mode, fold-threshold, interval-count, finite-difference, and confluent-limit audits.
- docs/AUDIT_001.md through docs/AUDIT_019.md — source, mathematical, numerical, software, and literature audits.
- RESEARCH_STATUS.md — dated research log, current gate, limitations, and next tasks.
- RESULTS_REGISTRY.md — provenance table for the original archive's reported quantities.
- CHECKSUMS.sha256 — checksum manifest for the original archive files as originally supplied. It is retained as source provenance; after research edits it is not a checksum of every file in this Git repository.

## Setup and source tests

Extract the full source snapshot into a separate directory. Overlay the newer exact solver from this repository before testing, because the ZIP preserves the pre-Audit-019 source version:

    unzip superatom-paper-research-full.zip -d source-extracted
    cp code/ti_exact.py source-extracted/PRB_TI_Sphere_Research/code/ti_exact.py
    python -m pip install -r source-extracted/PRB_TI_Sphere_Research/requirements.txt
    cd source-extracted/PRB_TI_Sphere_Research
    python code/tests.py
    python code/tests_upgrades.py
    python research_code/verify_zero_mode_crossings.py

The 2026-12-11 clean rerun passed 16/16 core tests and 10/10 upgrade tests with BLAS thread counts limited to one. The repository-root confluent regression should be run from the repository checkout, not the extracted ZIP:

    python research_code/verify_confluent_ti_exact_limit.py

It tests the repeated-root branch of code/ti_exact.py and writes research_data/confluent_ti_exact_limit_check.json. The full numerical checks and derivation are in docs/AUDIT_019.md.

The global first-fold verifier and j=7/2 finite-difference verifier are stored as gzip-compressed Python source files under research_code/. Extract them with gzip -dc file.py.gz > file.py before running; their exact generated result files are likewise preserved in research_data/ as .json.gz. See docs/AUDIT_018.md.

## Research status and scientific caution

Gioia et al., Physical Review B 100, 205417 (2019), already derive the arbitrary-j spherical hard-wall spectrum for the same continuum TI model and report the Bi2Te3-like two-radius gap closure. The current work does **not** claim a new spherical spectrum, a new quantization equation, or a new Bi2Te3 prediction.

The latest interval-enclosed global first-fold analysis is complete for j=1/2, 3/2, 5/2, 7/2, and 9/2 within the ideal continuum hard-wall model. It does not cover all j, establish lattice/boundary robustness, or produce a material-specific prediction. The higher-j q=130 finite-difference example is a model check, not a material mapping. Novelty and a physical consequence beyond the known spectrum remain open. **This is not a manuscript and is not submission-ready.** Read docs/AUDIT_016.md and docs/AUDIT_018.md together with RESEARCH_STATUS.md before using any claim.

## Citation / reuse

This is a research archive, not a released software product. No license has been added because the ownership and licensing status of all original source materials has not been independently established. Obtain permission before redistributing third-party content.
