# Superatom and spherical topological-insulator research archive

An independent computational research archive containing two distinct studies. They are maintained together because they were developed in the same project history; **no physical mechanism connecting them has been established**.

## Research tracks

### 1. Spherical jellium with spin–orbit coupling

A spherical-jellium model with phenomenological spin–orbit coupling (SOC), used to examine shell rearrangements, total-energy calculations, and comparisons between SOC profiles.

### 2. Continuum spherical topological-insulator model

A continuum spherical topological-insulator (TI) model with hard-wall confinement, radial spectra, finite-size scaling, and a lattice comparison. The current audit focuses on zero-energy crossings and the mathematical structure of the associated threshold/fold conditions.

These tracks must be interpreted independently. Results from one model are not evidence for conclusions in the other.

## Current scientific status

- The original project log records **16/16 core tests** and **10/10 upgrade tests** passing. These are project test results, not independent scientific validation.
- The zero-mode verification script reproduces the two recorded (j=1/2), Bi₂Te₃-like zero-energy radii against the archived exact determinant, with finite-difference estimates converging under radial-grid refinement.
- A crossing-count argument is recorded for the lowest (j=1/2) sector of the ideal continuum hard-wall model.
- A complete root-count and threshold-ordering treatment for higher angular-momentum sectors remains unresolved.
- The lattice audit indicates that the relevant crossing radii are not large compared with the penetration length; the observed low-energy eigenvectors therefore do not establish well-localized surface modes.

## Literature and novelty boundary

Spherical hard-wall quantisation and finite-size gap closures have prior literature, including Gioia et al., *Physical Review B* **100**, 205417 (2019). Reproducing that spectrum or its reported Bi₂Te₃-like gap closures is not, by itself, a novel result.

The current zero-mode fold analysis is a candidate mathematical refinement. Its novelty relative to existing half-integer complex-Bessel results, its extension to (j\geq 3/2), and any physical consequence beyond the established spherical spectrum remain open questions. No claim of a new topological invariant, universal theorem, or submission-ready result is made.

## Repository contents and reproducibility status

The GitHub repository currently contains a partial bootstrap: selected TI source files, a zero-mode verification script, documentation, and an audit utility. It does **not** yet contain the complete computational source tree and datasets described in the research archive. The complete local snapshot was preserved separately as a Git bundle; the import instructions and integrity caveats are documented in:

- [GitHub import instructions](docs/GITHUB_IMPORT.md)
- [Repository import audit](docs/REPOSITORY_IMPORT_AUDIT.md)
- [Research status log](RESEARCH_STATUS.md)
- [Results registry](RESULTS_REGISTRY.md)

The original archive is described as containing 59 tracked files, including source code, numerical arrays, figures, validation logs, and tests. The current GitHub bootstrap should not be presented as a fully reproducible release until those materials have been imported and checked against the manifest.

## Reproduction commands

Once the complete source tree and its declared environment are restored:

```bash
python -m pip install -r requirements.txt
sh run_all.sh --quick
python code/tests.py
python code/tests_upgrades.py
python research_code/verify_zero_mode_crossings.py
```

The quick workflow reuses shipped scan data where possible. Numerical results depend on the supplied data and software environment.

## Reusable audit tool

A standard-library CLI is provided at [`tools/superatom_audit.py`](tools/superatom_audit.py) to check arithmetic consistency, determinant residuals, and reported finite-difference convergence in the archived zero-mode audit. It is an audit/reporting aid, not a solver or independent scientific validation. See [`tools/README.md`](tools/README.md) for usage and [`tests/test_superatom_audit.py`](tests/test_superatom_audit.py) for its unit tests.

## Citation and reuse

This is a research archive, not a released software package. The ownership and licensing status of all original source materials has not been independently established. Do not assume that the source archive, third-party assets, manuscript, figures, or datasets are covered by a repository-level software licence. Obtain permission before redistributing material whose rights are unclear.
