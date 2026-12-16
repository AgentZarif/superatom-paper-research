# Research status — updated 2026-12-16

## Project and current gate

The project is an audit of a finite spherical topological-insulator (TI) continuum model. The target is a possible *Physical Review B* paper, but the project is **not a manuscript and is not submission-ready**. The original archive also contains a spherical-jellium/SOC study; the two models remain separate unless a physical connection is established.

## Verified local checks

- Original core tests: **16/16 passed**.
- Upgrade tests: **10/10 passed**.
- `research_code/verify_zero_mode_crossings.py`: reproduced the two `j=1/2` Bi2Te3-like zero-energy radii, R/R0 approximately 7.5852205964 and 9.2609773334, against the archived exact determinant. The finite-difference estimates converge toward the exact roots under radial-grid refinement.
- The complete local repository contains 59 tracked files, including the original source code, numerical data arrays, validation logs, and figures. The full Git bundle is provided separately in the conversation.

## Mathematical results recorded in the research log

For the complex-decay-root regime, the spherical zero-mode fold condition reduces to an adjacent-order complex Bessel equation: J_(nu+1)(z) + i J_nu(z) = 0, with z = u - i a and nu = l + 1/2.

The exact j=1/2 sector reduces further to a real scalar fold equation. Its threshold sequence begins q1 = 13.759669771176105... and q2 = 28.141209542332024..., where q = 4BM/A^2. The research log records a complete crossing-count argument for this lowest sector: between successive thresholds q_n, there are 2n positive-radius zero crossings. This is a result for the ideal continuum hard-wall model only.

## What remains unresolved

1. A complete root-count and threshold-ordering theorem for j >= 3/2.
2. Whether the half-integer adjacent-order complex-Bessel results add anything beyond prior special-function literature.
3. Whether the fold classification implies a new physical prediction beyond Gioia et al. (2019), who already derived the spherical hard-wall spectrum and reported the Bi2Te3-like two-radius gap closure.
4. Robustness beyond the ideal continuum boundary condition and against lattice regularization.
5. The equality case in the archived no-zero-mode criterion A^2 = 4BM.

The lattice audit at q=19 gives xi/R0 = q/2 = 9.5; the crossing radii are not large compared with the penetration length. The observed low-energy eigenvectors are therefore not evidence for well-localized surface modes.

## Literature and novelty warning

Spherical hard-wall quantisation, finite-size gap closures, and lattice/penetration-depth limitations already have direct prior literature. The current zero-mode fold analysis is a candidate mathematical refinement, not an established novel PRB contribution. No novelty or acceptance claim is made.

## Additional audit utility (2026-12-16; unnumbered)

A standard-library CLI was added to check internal arithmetic consistency in the archived single-parameter zero-mode JSON. It is a convenience validator only. It does not search for roots, establish completeness of the root list, rerun the eigensolvers, or validate the full research archive. Its unit tests were authored but have not been executed in this environment.

## Repository completeness

This GitHub repository contains a partial bootstrap: documentation, selected TI solver files, a zero-mode verification script, and the added audit utility. It is not the complete 59-file source tree. The complete source tree, including binary NPZ, PKL, and PNG files, is preserved in the `superatom-paper-research-full.bundle`. See `docs/GITHUB_IMPORT.md` for the one-time complete import steps. Files mentioned in Checkpoints 007–014 but absent from the mounted snapshot are explicitly listed in `docs/REPOSITORY_IMPORT_AUDIT.md`; they must be recreated before being treated as reproducible artifacts.