# Milestone 016 — Reusable zero-mode audit utility

**Date:** 2026-12-16  
**Base:** Milestone 015 (local source consolidation and verification)  
**Scope:** Add a user-facing tool around the archived zero-mode audit without changing the physics solvers or promoting reproduction into a novelty claim.

## Delivered

- `tools/superatom_audit.py`: standard-library CLI that reads the archived audit JSON and emits either a concise human-readable report or machine-readable JSON.
- `tools/README.md`: requirements, commands, exit codes, validation scope, and interpretation limits.
- `tests/test_superatom_audit.py`: six unit tests covering a consistent fixture, parameter mismatch, incorrect reported errors, non-monotone convergence, missing convergence rows, and malformed input.
- Root README updated to expose the tool and tests.

## Validation design

The utility checks the identities (q=4BM/A^2) and (R_0=A/M), stored normalized radii, determinant residuals, finite-difference error arithmetic, and increasing grid sizes. It warns rather than silently passing off non-monotone convergence or local tangency as a theorem.

## Important boundary

This milestone adds an audit/reporting tool; it does not restore the missing original source tree or binary datasets, run the underlying eigensolvers, prove the zero-mode claims, or establish literature novelty. The unit tests have been authored but have not been executed in this work session. Do not describe them as passing until they are run in a Python environment.

## Next gate

1. Run `python tools/superatom_audit.py` against the committed JSON.
2. Run `python -m unittest discover -s tests -v`.
3. Reconcile the bootstrap tree with the full archive/bundle and its manifest; do not claim full reproducibility until the missing source/data/assets are imported and verified.
4. Continue the mathematical audit only after the source archive is available and the higher-(j) and equality-case gaps are addressed.

**Status:** utility and documentation committed; runtime verification pending.
