# Superatom / spherical topological-insulator research archive

> **Import state (2026-12-08):** This private GitHub branch currently contains the documentation bootstrap. The complete local project has 59 tracked files, including source code, raw numerical data, figures, and its Git history. To import the complete snapshot into this repository, use the portable bundle and commands in [docs/GITHUB_IMPORT.md](docs/GITHUB_IMPORT.md). Do not regard the bootstrap alone as the complete source archive.

This repository preserves the computational project `superatom_topology_v2` and the subsequent audit work on its spherical topological-insulator (TI) model. The project contains two physically distinct studies:

1. A spherical-jellium model with phenomenological spin–orbit coupling (SOC), shell rearrangements, total-energy calculations, and SOC-profile comparisons.
2. A continuum spherical topological-insulator model with hard-wall confinement, radial spectra, finite-size scaling, and a lattice comparison.

They are kept together here because they arrived in one source archive, **not** because a physical connection between them has been established. Do not merge their conclusions without demonstrating such a connection.

## Repository layout

- `code/` — original jellium and TI solvers, analysis, figure generation, and validation tests.
- `data/` — original numerical arrays, summaries, validation logs, and results registry data.
- `figures/` — original figures from the computational archive.
- `research_code/` and `research_data/` — the first additional zero-mode audit and its verification output.
- `docs/AUDIT_001.md` — source/literature audit and the initial zero-mode derivation.
- `RESEARCH_STATUS.md` — dated research log, current gate, limitations, and next tasks.
- `RESULTS_REGISTRY.md` — provenance table for the original archive's reported quantities.
- `CHECKSUMS.sha256` — checksum manifest for the original archive files as originally supplied. It is retained as source provenance; after the research edits, it is not a checksum of every file in this Git repository.
- `docs/REPOSITORY_IMPORT_AUDIT.md` — inventory and integrity caveats for the GitHub import.

## Setup and tests

```bash
python -m pip install -r requirements.txt
sh run_all.sh --quick
python code/tests.py
python code/tests_upgrades.py
python research_code/verify_zero_mode_crossings.py
```

The full reproduction workflow is described in `run_all.sh`; the quick workflow reuses the shipped scan data where possible. Numerical results depend on the shipped data and software environment.

## Research status and scientific caution

The spherical hard-wall TI spectrum and its material-dependent finite-size gap closures were already studied in prior literature, including Gioia et al., *Physical Review B* **100**, 205417 (2019). Reproducing the known spherical spectrum or its Bi₂Te₃-like gap closures is not by itself a novel result. The current research direction investigates whether the zero-mode fold/threshold structure admits a mathematically complete classification and yields a new physical consequence beyond that prior work.

A complete analytic classification is recorded for the `j=1/2` sector in the current research log. Higher-angular-momentum completeness, novelty against the half-integer complex-Bessel literature, and robust consequences for lattice-regularized systems remain unresolved. **This is not a manuscript and is not submission-ready.** See `RESEARCH_STATUS.md` and `docs/REPOSITORY_IMPORT_AUDIT.md` before using any claim.

## Citation / reuse

This is a research archive, not a released software product. No license has been added because the ownership and licensing status of all original source materials has not been independently established. Obtain permission before redistributing third-party content.
