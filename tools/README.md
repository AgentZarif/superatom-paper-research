# Superatom audit utility

## Purpose

`tools/superatom_audit.py` is a small, dependency-free command-line utility for checking the internal consistency of the archived zero-mode audit. It is deliberately separate from the physics solvers: it does not calculate eigenvalues, prove a theorem, establish physical validity, or assess novelty.

## Requirements

- Python 3.10 or newer
- Standard library only

## Run

From the repository root:

```bash
python tools/superatom_audit.py
python tools/superatom_audit.py --json
python tools/superatom_audit.py path/to/another_audit.json --tolerance 1e-7
```

The default input is `research_data/zero_mode_crossing_audit.json`. Exit status is 0 when the report is internally consistent, 1 when validation errors are found, and 2 when the input cannot be read or parsed.

## What it checks

- Dimensionless parameter identities (q=4BM/A^2) and (R_0=A/M).
- Agreement between each stored (R/R_0) and (R/R_0) calculated from the stored radius.
- Finite, sufficiently small normalized determinant residuals.
- Agreement between each reported finite-difference absolute error and (|R_{FD}-R_{exact}|).
- Increasing radial-grid sizes and whether the reported errors decrease.

Warnings are not silently promoted to errors. In particular, a non-monotone convergence sequence is flagged for review, not automatically declared mathematically invalid. The tool also preserves the archive's warning that the first-lobe tangency is numerical and does not establish a global root-count theorem.

## Tests

```bash
python -m unittest discover -s tests -v
```

The tests use synthetic input objects and require no research data or third-party packages.

## Interpretation

A successful report means only that the selected JSON file passes these consistency checks. It is not independent reproduction of the underlying calculation, validation of the Hamiltonian or boundary conditions, a proof of the recorded claims, or a literature novelty review. See the repository research-status documentation for the scientific limitations.
