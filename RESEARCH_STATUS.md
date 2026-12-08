# Research status — 2026-12-08

## Project and current gate

The project is an audit of a finite spherical topological-insulator (TI) continuum model. The target is a possible *Physical Review B* paper, but the project is **not a manuscript and is not submission-ready**. The original archive also contains a spherical-jellium/SOC study; the two models remain separate unless a physical connection is established.

## Verified local checks

- Original core tests: **16/16 passed**.
- Upgrade tests: **10/10 passed**.
- \`research_code/verify_zero_mode_crossings.py\`: reproduced the two \`j=1/2\` Bi2Te3-like zero-energy radii, R/R0 approximately 7.5852205964 and 9.2609773334, against the archived exact determinant. The finite-difference estimates converge toward the exact roots under radial-grid refinement.
- The complete local repository contains 59 tracked files, including the original source code, numerical data arrays, validation logs, and figures. The full Git bundle is committed in the repository.
- The ZIP archive and Git bundle are stored at the repository root. The source archive has been extracted and independently checked in the working environment.

## Mathematical results recorded in the research log

For the complex-decay-root regime, the spherical zero-mode fold condition reduces to an adjacent-order complex Bessel equation. In the earlier j=1/2 convention this is recorded as J_(nu+1)(z) + i J_nu(z) = 0, with z = u - i a and nu = l + 1/2; the conjugate upper-half-plane convention is used in Audit 010.

The exact j=1/2 sector reduces further to a real scalar fold equation. Its threshold sequence begins q1 = 13.759669771176105... and q2 = 28.141209542332024..., where q = 4BM/A^2. The research log records a complete crossing-count argument for this lowest sector: between successive thresholds q_n, there are 2n positive-radius zero crossings. This is a result for the ideal continuum hard-wall model only.

## Checkpoint 016 — higher-angular-momentum fold calculation

A new derivation reduces the archived arbitrary-j hard-wall determinant to
Re[J_(nu+1)((1+ic)u)/J_nu((1+ic)u)] = 0, where nu=j=l+1/2, u=beta R, c=1/sqrt(q-1), and beta=sqrt(4BM-A^2)/(2B), for q>1.

Using the Bessel Riccati identity, any fold of this scalar equation satisfies J_(nu+1)(z)=±i J_nu(z). The selected low-u branch has the plus sign. Numerical folds were located for j=1/2 through 21/2. The tabulated thresholds rise from q*=13.7596697712 at j=1/2 to q*=624.3725967265 at j=21/2.

For each l=0,...,10, two nearby roots at q=1.02q* were checked against the archived exact determinant for both parity sectors. Maximum normalized determinant residual: 1.41e-13. A finite scan of q=19 over 0.05<=u<=80 found two sign-changing roots at j=1/2 and none at j=3/2,...,21/2. This is not a proof that no missed roots or tangencies exist.

A high-l numerical probe at l=20,50,100,200,500 trends toward nu*c_nu=1/2 and q*/nu^2=4. It supports the leading asymptotic coefficients numerically but does not provide a uniform error bound.

Artifacts added on branch \`research/checkpoint-016-higher-j-thresholds\`:
- \`docs/AUDIT_010.md\`
- \`research_code/higher_j_zero_mode_thresholds.py\`
- \`research_data/higher_j_zero_mode_thresholds.csv\`

The script also writes a JSON result file when run. The full audit details the numerical setup, determinant checks, literature boundary, and proof obligations.

## What remains unresolved

1. A complete root-count and threshold-ordering theorem for j >= 3/2.
2. Whether the half-integer adjacent-order complex-Bessel results add anything beyond prior special-function literature.
3. Whether the fold classification implies a new physical prediction beyond Gioia et al. (2019), who already derived the spherical hard-wall spectrum and reported the Bi2Te3-like two-radius gap closure.
4. Robustness beyond the ideal continuum boundary condition and against lattice regularization.
5. The equality case in the archived no-zero-mode criterion A^2 = 4BM.
6. A uniform large-l remainder estimate for the fold asymptotics.

The lattice audit at q=19 gives xi/R0 = q/2 = 9.5; the crossing radii are not large compared with the penetration length. The observed low-energy eigenvectors are therefore not evidence for well-localized surface modes.

## Literature and novelty warning

Spherical hard-wall quantisation, finite-size gap closures, and lattice/penetration-depth limitations already have direct prior literature. Gioia et al. (2019) give arbitrary-j hard-wall quantization and report the Bi2Te3-like two-radius gap closure. NIST DLMF §10.21(ix) points to Olver (1954) for complex Bessel/Hankel zero distributions and half-integer-order extensions. The current fold-threshold table is a candidate mathematical refinement, not an established novel PRB contribution. No novelty or acceptance claim is made.

## Repository completeness

The private repository contains the committed ZIP archive and Git bundle at its root, as well as the original text bootstrap. The Checkpoint 016 branch adds the derived audit, executable numerical script, and CSV table; it does not yet unpack all source archive binaries into ordinary tracked paths. The complete bundle remains the preferred source for original Git history and binary data. Files mentioned in earlier checkpoints but absent from the source snapshot must still be recovered or recreated and independently validated before they are treated as reproducible artifacts.


## Audit 011 — bounded argument-principle check

The fold equation on the selected upper-half-plane branch is equivalent to zeros of F_nu(z)=J_(nu+1)(z)-iJ_nu(z). A multi-start Newton enumeration was compared with a 50-decimal-digit mpmath argument-principle winding count on the rectangle 0.001<Re(z)<45, 0.001<Im(z)<5, using 3,000 points per edge.

For j=1/2, 3/2, 5/2, 7/2, the Newton counts and winding numbers agree: 14, 13, 13, and 12. The first fold thresholds in that rectangle are respectively q=13.7596697712, 35.4349352749, 66.1867894391, and 105.8135593937. This closes the finite-domain enumeration gap for these four sectors, subject to numerical contour accuracy.

The l=5/2 and 7/2 contour minima are very small (about 4.0e-9 and 8.1e-13), so those counts are flagged for higher-precision and contour-resolution convergence checks. The rectangle is finite; Audit 011 does not establish global first-fold minimality in the entire first quadrant.

Artifacts on this branch:
- docs/AUDIT_011.md
- research_code/complex_fold_argument_principle.py
- research_data/complex_fold_argument_principle.json (generated when the script runs)

?; // placeholder
