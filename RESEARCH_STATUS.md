# Archived research status — frozen 2026-12-17

> **ARCHIVED HISTORICAL RECORD.** This document preserves the earlier physics-research investigation for provenance and reproducibility. That research track is closed as a development objective: no further physics-discovery milestones, conjectures, or paper-first work are planned under Superatom. The maintained project is now the standalone Superatom TI Toolkit, and future work is software engineering only. See [the software roadmap](docs/SOFTWARE_ROADMAP.md).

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

The public GitHub repository contains the committed ZIP archive and Git bundle at its root, as well as the original text bootstrap. The Checkpoint 016 branch adds the derived audit, executable numerical script, and CSV table; it does not yet unpack all source archive binaries into ordinary tracked paths. The complete bundle remains the preferred source for original Git history and binary data. Files mentioned in earlier checkpoints but absent from the source snapshot must still be recovered or recreated and independently validated before they are treated as reproducible artifacts.


## Audit 011 — bounded argument-principle check

The fold equation on the selected upper-half-plane branch is equivalent to zeros of F_nu(z)=J_(nu+1)(z)-iJ_nu(z). A multi-start Newton enumeration was compared with a 50-decimal-digit mpmath argument-principle winding count on the rectangle 0.001<Re(z)<45, 0.001<Im(z)<5, using 3,000 points per edge.

For j=1/2, 3/2, 5/2, 7/2, the Newton counts and winding numbers agree: 14, 13, 13, and 12. The first fold thresholds in that rectangle are respectively q=13.7596697712, 35.4349352749, 66.1867894391, and 105.8135593937. This closes the finite-domain enumeration gap for these four sectors, subject to numerical contour accuracy.

The l=5/2 and 7/2 contour minima are very small (about 4.0e-9 and 8.1e-13), so those counts are flagged for higher-precision and contour-resolution convergence checks. The rectangle is finite; Audit 011 does not establish global first-fold minimality in the entire first quadrant.

Artifacts on this branch:
- docs/AUDIT_011.md
- research_code/complex_fold_argument_principle.py
- research_data/complex_fold_argument_principle.json (generated when the script runs)


## Checkpoint 018 — critical equality \(A^2=4BM\) (2026-12-09)

- Completed the previously unresolved equality case in the zero-mode exclusion argument for the ideal continuum spherical hard-wall model.
- At \(A^2=4BM\), the two positive decay parameters coalesce at \(p_0=A/(2B)\). The correct critical radial basis is confluent: divide the two-column determinant by \(p_+-p_-\) before taking the limit.
- The limiting determinant is the adjacent-order Wronskian \(R[i_l'(x)i_{l+1}(x)-i_l(x)i_{l+1}'(x)]\), \(x=p_0R\). Writing \(r_l=i_{l+1}/i_l=I_{l+3/2}/I_{l+1/2}\), this is \(-R i_l(x)^2 r_l'(x)\). Watson's strict monotonicity theorem for \(I_{\nu+1}/I_\nu\), \(\nu\geq-1/2\), makes the Wronskian strictly negative; the reversed parity order gives the opposite, strictly positive sign.
- This analytically closes the equality case and, together with Audit 001, the zero-mode exclusion for \(A^2\geq4BM\) (q<=1), with A,B,M positive and within the same hard-wall model.
- Added docs/AUDIT_012.md, research_code/verify_critical_equality_limit.py, and research_data/critical_equality_limit_check_summary.json.
- Numerical limit check: orders l=0,1,2,5,10; radii R=0.1,1,2,5,10; four decreasing root splits. Maximum relative error at split 1e-5 is 9.96e-10. Ratio-derivative samples for l=0..12 are positive, while the proof uses the cited theorem rather than finite sampling.
- Confirmed a software edge case: archived ti_exact.F returns zero in all 24 tested (j, parity, R) samples at q=1 because its root-separation normalization is singular when the two bulk roots coincide. This is a false-zero diagnostic; the helper script and audit specify the confluent determinant. The general energy solver was not rewritten.
- Full base-source validation in the current runtime: core suite 16/16 passed with BLAS thread count limited to one; upgrade suite 10/10 passed; verify_zero_mode_crossings.py reproduced both j=1/2 exact roots with determinant residuals 0 and 1.74e-16. The core suite had exceeded the execution limit without the thread limit.

## Current branch validation notes

- Higher-j low-u fold table in Audit 010 was re-evaluated directly for l=0..10: the fold ratios satisfy S=J_(nu+1)/J_nu=i, fold-equation residuals are at or below 2.9e-12, and each q=1.02q* calculation finds the nearby root pair. The maximum archived exact-determinant residual across the pair/parity checks is 1.41e-13.
- Audit 011's bounded argument-principle claims remain pending an independent full rerun of its committed script in the current runtime. Do not rely on its root-count table as a certified result yet; the rectangle is finite and any contour computation is numerical, not interval-certified.
- The current research target remains a proof of global higher-j root/fold completeness and a defensible physical consequence beyond the already-published spherical TI spectrum. No manuscript or novelty claim is made.


## Checkpoint 019 — exact higher-j fold nondegeneracy and pair-birth law (2026-12-09)

- For every nonzero first-quadrant solution of J_(nu+1)(z)-iJ_nu(z)=0, with z=(1+ic)u and nu=l+1/2, the Riccati identity gives S'(z)=-i(2nu+1)/z at S=J_(nu+1)/J_nu=i.
- Derived exact fold derivatives: g_u=0, g_c=(2nu+1)/(1+c^2)>0, and g_uu=2(2nu+1)/u>0. Thus every such fold is a strict local minimum and is nondegenerate; the complex zero is simple for z!=0.
- Since dc/dq=-c^3/2, the local pair-birth half-separation is
  sqrt[u_* c_*^3 (q-q_*)/(2(1+c_*^2))] + o(sqrt(q-q_*)).
  This gives an explicit local coefficient for every fold, not just j=1/2.
- Added docs/AUDIT_013.md and research_code/verify_general_fold_pair_birth.py.
- Numerical validation at selected low-u folds for j=1/2 through 11/2 and relative q offsets 1e-4,1e-6,1e-8: measured/predicted half-separation ratios converge to 1; maximum normalized archived exact-determinant residual across both parity checks is 1.05e-14.
- This is a local fold theorem only. Global first-threshold minimality for l>=1, complete first-quadrant zero enumeration, threshold ordering, and new physical consequences remain open.


## Audit 011 rerun — bounded fold-zero enumeration (2026-12-09)

The original Audit 011 contour implementation was replaced with a corrected and substantially faster spherical-Bessel recurrence. The committed code uses
j_0=sin(z)/z, j_1=sin(z)/z^2-cos(z)/z, and j_(l+1)=(2l+1)j_l/z-j_(l-1). It was independently executed at 80 decimal digits with 250, 500, 1,000, 2,000, and 4,000 boundary subdivisions per edge, and cross-checked against a dense multi-start SciPy Newton search.

For the rectangle 0.001<Re(z)<45 and 0.001<Im(z)<5:
- j=1/2: 14 Newton roots; all five windings equal 14.
- j=3/2: 13 Newton roots; all five windings equal 13.
- j=5/2: 13 Newton roots; all five windings equal 13.
- j=7/2: 12 Newton roots; all five windings equal 12.

At the finest contour resolution, the maximum phase increments are 0.01423, 0.70170, 1.40629, and 2.11059, respectively, all below pi. The minimum boundary magnitudes are 1.21523e-3, 4.71310e-4, 1.33314e-7, and 2.69344e-11. The last sector remains delicate because its minimum boundary value is small. The first five q_fold values in each sector are recorded in docs/AUDIT_011.md and research_data/complex_fold_argument_principle_summary.json.

The script writes the full roots and contour-resolution record to research_data/complex_fold_argument_principle.json when run. This is a sampled high-precision argument-principle audit, not an interval-certified winding count. The agreement with dense Newton search and resolution stability supports completeness only inside the finite rectangle; it does not prove a global first-fold theorem.


## Audit 014 — enlarged finite-domain fold-zero count (2026-12-09)

The corrected spherical-Bessel recurrence was run on the larger rectangle 0.001<Re(z)<100, 0.001<Im(z)<10. At 70 decimal digits, sampled argument-principle winding counts were stable across 750, 1,500, and 3,000 points per edge. Dense multi-start SciPy Newton enumeration agreed exactly:
- j=1/2: 31 zeros;
- j=3/2: 31 zeros;
- j=5/2: 30 zeros;
- j=7/2: 30 zeros.

The first fold q values in all four sectors are unchanged from Audit 011. The largest finest-resolution phase step is 2.26514 (<pi); the smallest boundary |F| is 2.69e-11 for j=7/2. This is substantially stronger bounded-domain evidence that no lower-q fold was missed inside the enlarged rectangle.

Artifacts:
- docs/AUDIT_014.md
- research_code/complex_fold_extended_domain.py
- research_data/complex_fold_extended_domain_summary.json
- The full root list and contour samples are generated in research_data/complex_fold_extended_domain.json when the script runs.

The larger rectangle does not establish a global first-fold theorem. The winding is sampled and not interval-certified, and no zeros outside the finite rectangle are counted.


## Audit 015 — j=3/2 finite-difference confirmation (2026-12-09)

A higher-angular-momentum pair was checked against the original radial finite-difference Hamiltonian. For A=B=1, M=10, q=4BM/A^2=40, j=3/2, the scalar Bessel-ratio equation gives u=beta R values 4.863553928705106 and 5.306564657585434, hence R=1.5575838230700534 and 1.6994608033329595. The archived exact determinant vanishes in both parity sectors with maximum absolute normalized residual 2.23e-15.

The radial Hamiltonian in code/ti_sphere.py was then used with parity +1 and n=80,100,120,160,200,240,320,400 radial points. The signed eigenvalue nearest zero was bracketed and polished at each n. Errors in the two crossing radii decrease from 1.52e-4 and 1.43e-4 at n=80 to 6.21e-6 and 5.83e-6 at n=400. At the exact roots the parity-minus finite-difference eigenvalues have the opposite signs from parity-plus, and the exact determinant vanishes in both parities.

Artifacts:
- docs/AUDIT_015.md
- research_code/verify_higher_j_finite_difference.py
- research_data/higher_j_finite_difference_summary.json
- The full radius/grid sequence is generated in research_data/higher_j_finite_difference_check.json when the script runs.

This confirms one numerical j=3/2 crossing pair in the finite-difference realization of the same hard-wall model. It does not prove global root-count completeness, establish a material-specific parameter set, or establish robustness to other boundary conditions. The already-published hard-wall spectrum remains a novelty constraint.


## Audit 016 — prior-art boundary and material-parameter mapping (2026-12-09)

A targeted comparison against Gioia et al., Phys. Rev. B 100, 205417 (2019), DOI 10.1103/PhysRevB.100.205417, establishes an important novelty boundary. Their Hamiltonian maps unitarily to the archive model under U=tau_x, with M=-Delta_0/2, B=gamma/k_Delta, and A=gamma. Thus q=4BM/A^2=-2 Delta_0/(gamma k_Delta). Their Eqs. (21)-(28) and (31)-(34) derive the arbitrary-j spherical hard-wall spectrum, and their Fig. 1 plots j=1/2,3/2,5/2 for Bi2Se3-, Bi2Te3-, and Sb2Te3-like parameters. They report the known two-radius Bi2Te3-like gap closing and discuss higher-j subband inversions. The current archive's zero-energy Bessel ratio is a special-case reduction of this published general spectrum, not a new quantization equation.

Using the paper's rounded Table-I parameters gives q≈18.9744 (Bi2Te3), 4.5960 (Sb2Te3), 2.3636 (Bi2Se3), 0.8016 (HgTe), 0.07813 (Pb0.81Sn0.19Se), and <=0.05 (Pb0.54Sn0.46Te). The numerically located low-u fold values for j=1/2,3/2,5/2,7/2 are q*=13.75967,35.43494,66.18679,105.81356. Within this six-material table, only Bi2Te3 exceeds the computed j=1/2 threshold; no listed material exceeds the computed j=3/2 threshold. This matches the qualitative material examples in Gioia et al. and is not a new material claim.

The q=40 example used in Audit 015 corresponds to Delta_0/(gamma*k_Delta)=-20, outside the ratios in the cited material table. Gioia et al. caution that large absolute values of this ratio can make remote-band-related evanescent contributions comparable in scale, signaling impending breakdown of the continuum-model approach. The q=40 pair therefore remains a verified mathematical-model example, not a real-material prediction.

Special-function prior art is also substantial: NIST DLMF §10.21(ix) points to Olver (1954) for complex-zero distributions and half-integer-order extensions; Davies (1973) studies related complex-zero problems for linear combinations of spherical Bessel functions and derivatives. The exact adjacent-order half-integer family and its fold-threshold ordering were not settled by the targeted searches, but absence of a search hit does not establish novelty.

Artifacts:
- docs/AUDIT_016.md
- research_data/gioia_material_q_threshold_comparison.csv

Revised claim boundary: the candidate contribution is a parameter-resolved fold/threshold analysis and local pair-birth law for zero crossings within a known arbitrary-j spherical hard-wall spectrum. Arbitrary-j quantization, the continuum model, and the j=1/2 Bi2Te3-like gap closure are prior art. PRB novelty remains unestablished pending a global higher-j first-fold theorem, rigorous zero-count control, uniform large-j remainder bounds, deeper special-function comparison, and a physical consequence robust beyond the ideal hard-wall continuum assumptions.


## Audit 017 — interval-certified global first folds for j=1/2, 3/2, 5/2 (2026-12-09)

The previous numerical search was upgraded into a global first-fold argument for the first three angular sectors.

### Analytic localization

Using the explicit spherical-Hankel representation, define finite Laurent polynomials A_l and B_l such that at any first-quadrant fold zero z=x+iy,
exp(-2y)=|B_l(z)/A_l(z)|. Triangle bounds give |B_l/A_l| >= K/r for r>=r0, with (r0,K) equal to (1,1/3), (3,3/11), (10,15/31), and (18,20/31) for l=0,1,2,3. If q_fold=1+(x/y)^2<=Q, then r<=sqrt(Q)y and
2y<=log(sqrt(Q)y/K).
Choosing Q rounded upward from each candidate threshold gives quarter-disk radius bounds 5.03589024, 11.00567915, 13.55729147, and 16.74985349. Thus any fold with q no larger than the candidate threshold must lie inside radii 5.1, 11.1, 14, and 18 respectively.

### Origin exclusion and contour count

The entire auxiliary function K_l has a known origin factor. After dividing it out, L_l=K_l/z^(2l+3) is analytic and nonzero near z=0. A Taylor-series majorant bounds the relative variation of L_l on |z|<=sqrt(2)/10 by 0.233466, 0.205180, and 0.193077 for l=0,1,2, all below 1/4. This removes the spurious zero at the origin from the fold count.

For the positive-real axis, outer quarter-circle and positive-imaginary-axis segments, mpmath.iv interval enclosures bound K_l at each contour midpoint and K_l' over a box enclosing the segment. Adaptive cells are accepted only when the derivative bound times half the path length is smaller than 0.95 times the lower bound on |K_l(midpoint)|. Each segment image therefore lies in a disk excluding zero, and its principal endpoint phase increment equals the continuous phase increment. The inner quarter-circle is handled using the known z^(2l+3) phase and the Taylor enclosure of L_l.

The resulting interval winding counts are exactly 1, 2, and 3 for l=0,1,2. The sums of interval endpoint arguments enclose those integers uniquely. Each counted zero was also isolated in a disjoint 1e-18-by-1e-18 real/imaginary box using a Krawczyk inclusion. The interval q_fold ranges are strictly ordered within each sector.

Therefore, the lowest q_fold values 13.759669771176105..., 35.434935274891596..., and 66.186789439151949... are globally minimal in their respective first-quadrant fold families for j=1/2, 3/2, and 5/2. This is the first global first-fold result in the project beyond the original j=1/2 numerical work.

### Artifacts

- docs/AUDIT_017.md
- research_code/verify_global_first_fold_low_sectors.py
- research_data/global_first_fold_low_sectors_summary.json
- The executable script also writes the more detailed research_data/global_first_fold_low_sectors.json.

### Remaining boundary

The l=3 tail localization is derived, but its interval contour count is not completed. No global result is claimed for j>=7/2. The result concerns the ideal continuum hard-wall model only; it neither overcomes the known arbitrary-j spectrum prior art nor establishes robustness or a material-specific prediction.


## Checkpoint 022 — clean-room global first-fold proof extended through j=9/2 (2026-12-11)

This checkpoint supersedes earlier status statements that interval verification had only been completed through j=5/2 or j=7/2. A clean-room verifier was written from the mathematical reduction and independently rerun against the source archive. It uses mpmath interval arithmetic at 60 decimal digits for the contour, 80-digit point roots, explicit origin and inner-arc phase bounds, exact Laurent-polynomial tail inequalities, and Krawczyk root-box inclusions.

The certified first-quadrant zero counts are:
- j=1/2: 1 root in radius R=5.1, 26 adaptive contour cells.
- j=3/2: 2 roots in R=11.1, 65 cells.
- j=5/2: 3 roots in R=14, 189 cells.
- j=7/2: 4 roots in R=18, 1,375 cells.
- j=9/2: 7 roots in R=30, 18,001 cells.

Each interval winding count matches the number of Krawczyk-isolated roots. All root-box inclusions are strict, all q_fold intervals are disjoint and ordered, the small-origin disk is excluded, the inner-arc phase-variation bound is strictly below pi, and the analytic tail inequality confines any candidate with q_fold no larger than the first listed threshold to the certified quarter-disk. Therefore the first fold is globally minimal for j=1/2,3/2,5/2,7/2,9/2 within the ideal continuum spherical hard-wall model. This is not a proof for every half-integer j.

First-threshold values:
- j=1/2: q*=13.75966977117610547...
- j=3/2: q*=35.43493527489159617...
- j=5/2: q*=66.18678943915194908...
- j=7/2: q*=105.81355939367535423...
- j=9/2: q*=154.18768918739940146...

The inner-arc phase bounds that were missing from the earlier proof write-up are 0.9440015688, 0.7599089479, 0.6836840257, 0.6420092362, and 0.6157393244 radians respectively. This repairs an actual logical gap: origin zero-freeness alone does not justify choosing the principal endpoint argument on the inner contour arc.

Artifacts committed:
- docs/AUDIT_018.md
- research_code/verify_global_first_fold_l0_to_l4.py.gz
- research_data/global_first_fold_l0_to_l4.json.gz
- research_data/global_first_fold_l0_to_l4_summary.json
- research_code/verify_j7_2_finite_difference.py.gz
- research_data/j7_2_finite_difference_check.json.gz
- research_data/validation_rerun_2026-12-11.json

The compressed files are byte-for-byte gzip copies of the clean-room Python verifier and its full generated outputs. Extract source with gzip -dc file.py.gz > file.py before running; commands are in Audit 018.

### Independent j=7/2 finite-difference confirmation

At A=B=1, M=32.5, q=130, j=7/2, the exact Bessel-ratio equation gives radii 1.2858295904081087 and 1.377866056800972. The archived exact determinant vanishes in both parities with maximum absolute normalized residual 2.92e-15. The original radial finite-difference Hamiltonian reproduces both crossings for both parities on grids n=80 through 400. At n=400 the maximum radius error is 5.22e-6. This is a mathematical-model cross-check, not a mapped material prediction.

### Regression rerun and execution notes

On 2026-12-11, from a clean extraction of the committed source ZIP, with OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1, MKL_NUM_THREADS=1, NUMEXPR_NUM_THREADS=1:
- code/tests.py: 16/16 passed.
- code/tests_upgrades.py: 10/10 passed.
- research_code/verify_zero_mode_crossings.py: completed; the two j=1/2 radii reproduce the archived exact determinant with maximum residual 1.74e-16.

A stricter experiment at 80 interval digits and a 0.90 contour-cell acceptance factor exceeded the current execution limit. It is not counted as a pass. The next l=5 (j=11/2) global interval proof also exceeded the execution limit; no global result is claimed for j>=11/2. The executable 60-digit verifier and outputs are the completed reproducible result.

### Scientific boundary

Gioia et al. (2019) already derive the arbitrary-j spherical hard-wall spectrum for this model. This project adds a parameter-resolved global first-fold classification for the first five angular sectors; it does not claim a new spectrum, new quantization equation, real-material prediction, or boundary/lattice robustness. The q=130 example lies outside the six-material parameter table checked in Audit 016. Novelty and a physical consequence beyond the known hard-wall spectrum remain open.


## Checkpoint 023 — repeated-root residual repaired in the exact solver (2026-12-11)

Audit 012 proved that the ideal hard-wall model has no zero-energy state at the critical equality \(A^2=4BM\), but the archived numerical residual still returned zero at every tested radius because it divided a coincident-root determinant by the vanishing root-separation factor. This was a real solver defect, not merely a missing comment.

The tracked code/ti_exact.py now evaluates the confluent divided-difference limit when the relative \(k^2\)-root separation is at most \(10^{-5}\). For \(x=k^2\), \(f_a(x)=j_{l_a}(\sqrt{x}R)\), and \(f_b(x)=j_{l_b}(\sqrt{x}R)\), the determinant quotient is
\[
\lim_{x_2\to x_1=x}\frac{D(x_1,x_2)}{x_2-x_1}
=f_a\rho'f_b+f_a\rho f_b'-f_a'\rho f_b.
\]
The implementation uses the derivatives of the two sector-dependent spinor amplitude ratios and preserves the continuous limit of the original normalization. The early switch also avoids cancellation when roots are close but not yet bit-identical. At common-boundary-factor zeros, where the original normalization diverges, it returns a large finite sentinel instead of a false zero. A coincident zero-wave-number corner remains a separate singular case and raises FloatingPointError; the solver does not silently classify it.

### Regression evidence

Added research_code/verify_confluent_ti_exact_limit.py and research_data/confluent_ti_exact_limit_summary.json. The full generated output is reproduced by the script.

Coverage:
- \(A=B=1,M=1/4,E=0,q=1\);
- \(j=1/2,3/2,5/2,7/2,9/2,11/2\);
- both parities;
- six radii \(R=0.1,0.7,1.7,3.2,5,9\);
- 72 exact-equality residual cases and 1,008 continuity comparisons from both sides, with \(|q-1|\) from \(10^{-3}\) to \(10^{-11}\).

All 72 equality residuals are finite and strictly positive; the range is [0.1413838904, 0.4999871799]. At \(|q-1|=10^{-7}\), the maximum absolute difference from the equality value is \(5.00316\times10^{-8}\); at \(10^{-11}\), it is \(6.23068\times10^{-12}\). This confirms numerical continuity of the residual from both sides.

After the final \(10^{-5}\) separation threshold and normalization were applied:
- code/tests.py: **16/16 passed**.
- code/tests_upgrades.py: **10/10 passed**.
- research_code/verify_confluent_ti_exact_limit.py: **PASS**, 72 equality cases and 1,008 continuity comparisons.
- research_code/verify_zero_mode_crossings.py: rerun completed; status remains “reproduced; not a novelty claim”.

Artifacts:
- code/ti_exact.py — patched exact solver.
- docs/AUDIT_019.md — derivation and code behavior.
- research_code/verify_confluent_ti_exact_limit.py — executable regression.
- research_data/confluent_ti_exact_limit_summary.json — compact result summary.

README.md now tells users to overlay the updated tracked code/ti_exact.py onto the original ZIP extraction before running the source tests, because the committed ZIP intentionally preserves the pre-repair source archive. Audit 012 section 6 is marked as a historical defect, now repaired by this checkpoint.

### Scope

This fix makes the exact determinant residual well behaved at the repeated-root limit in the tested regime. It does not rewrite the full solver into an explicit generalized-eigenfunction basis at every possible multiple-root configuration. The analytic no-zero theorem at equality remains the Wronskian/modified-Bessel monotonicity result in Audit 012; the new test is a numerical regression, not a replacement proof.

## Checkpoint 024 — first usable toolkit interface (2026-12-12)

The repository now includes an installable Python package and CLI for the continuum spherical hard-wall TI model. This is a software deliverable, not an additional physical novelty claim.

### User-facing functionality

- `superatom_ti.TIModel` validates finite positive A, B, M and exposes q=4BM/A^2.
- `determinant_residual` evaluates the audited normalized exact determinant for a specified E, j, parity, and radius.
- `scan_zero_modes` searches a radius interval for E=0 candidates.
- `scan_energy_levels` searches an energy interval at fixed radius.
- CLI commands: `spherical-ti info`, `residual`, `zero-modes`, `spectrum`, and `validate`. All outputs are JSON.
- Historical scripts importing `ti_exact` retain a compatibility shim; the maintained solver backend is `superatom_ti/_exact.py`.
- Added packaging metadata, an install command, a usage guide, unit/regression tests, and GitHub Actions coverage for Python 3.10–3.12.

### Numerical safety and validation policy

The two scan commands use finite-grid local-minimum searches followed by bounded minimization. Their output explicitly identifies them as non-certified. A no-candidate result is not proof of absence, and the scans do not claim complete eigenvalue or zero-mode counts. Users are instructed to refine the grid and independently validate each candidate.

The smoke tests cover the known j=1/2 zero-mode pair at q=19 in both parity sectors, positive finite residuals at the repeated-root equality q=1, continuity near q=1, and candidate recovery by the radius scanner. The corrected CI workflow completed successfully on Python 3.10, 3.11, and 3.12, and the historical-source compatibility job also passed. The latter extracted the archived ZIP, overlaid the maintained package and compatibility shim, then passed the original core suite (16/16), upgrade suite (10/10), zero-mode reproduction, and the confluent repeated-root regression (72 equality cases and 1,008 continuity comparisons). An initial CI run exposed a legacy import-path issue in the shim; the shim was fixed to add the project root, and the subsequent full workflow passed.

### Release boundary

This is a reusable software interface, but it is not published as a package-registry release. The repository is public. The MIT license in `LICENSE` applies only to project source code and documentation authored for this repository by the named copyright holder(s); it does not license third-party software or the historical archive's independently licensed assets, datasets, raw results, manuscripts, figures, or CAD/STL files. Their ownership and reuse terms must be checked separately. The tool currently covers the continuum spherical TI model only; it does not merge conclusions from the separate jellium/SOC archive.

See `docs/TOOL_GUIDE.md` for use, `pyproject.toml` for packaging, and `.github/workflows/toolkit.yml` for the test workflow.

## Checkpoint 025 — independent radial solver and convergence diagnostics (2026-12-12)

Toolkit version 0.2.0 adds a second numerical route for the continuum spherical TI model. The exact determinant route is retained; the new route discretizes the radial Hamiltonian directly and diagonalizes a compact real-symmetric band matrix.

### User-facing additions

- Python API: `finite_difference_levels(...)` computes all radial finite-difference levels in an energy window.
- Python API: `convergence_study(...)` compares sorted levels across increasing grid sizes, reports level-count changes, adjacent differences, an observed order estimate, and a second-order Richardson limit estimate.
- CLI: `spherical-ti fd-spectrum` and `spherical-ti converge`.
- The banded matrix has half-bandwidth three and is assembled directly, avoiding a dense (2n\times2n) matrix.
- New scripts: `research_code/verify_toolkit_convergence.py` and `research_code/verify_toolkit_fd_operator.py`.
- New recorded outputs: `research_data/toolkit_convergence_example.json` and `research_data/toolkit_fd_operator_equivalence_summary.json`.

### Independent operator-equivalence audit

The compact banded operator was compared to the original archived `ti_sphere.sector_H` dense Hamiltonian and its banded eigensolve for:
- grid sizes 30, 60, 100, and 160;
- (j=1/2,3/2,5/2,7/2);
- both parities;
- the common energy interval ([-0.8,0.8]).

All 32 cases passed. Maximum absolute difference in the selected eigenvalues was 0.0 at the reported floating-point precision. This establishes equivalence of the compact implementation to the archived discretization for those cases. It does not establish convergence to the continuum operator.

### Grid-convergence benchmark

For the known (j=1/2), parity (+1), (q=19), (E=0) root at (R=1.5968885466001494), with (A=B=1), (M=4.75), the finite-difference energies were:
- (n=80): (3.9596376764\times10^{-4});
- (n=160): (1.0024542321\times10^{-4});
- (n=320): (2.5219084185\times10^{-5}).

The observed order estimate was 1.9921. A second-order Richardson estimate was (1.79\times10^{-9}). This is one benchmark demonstrating the expected (O(h^2)) trend; the estimate is not a rigorous error bound and must not be generalized to all levels or parameters.

### CI

The full workflow passed:
- package installation, unit tests, CLI smoke validation, and convergence benchmark on Python 3.10, 3.11, and 3.12;
- historical ZIP extraction and package overlay;
- original source tests 16/16 and upgrade tests 10/10;
- zero-mode reproduction;
- confluent repeated-root regression (72 equality cases and 1,008 continuity comparisons);
- all 32 archived-operator equivalence cases.

### Scope

This is a software and numerical-method improvement, not a new physical result. The finite-difference discretization is independent of the Bessel determinant calculation but reproduces the archive's original radial Hamiltonian. Convergence behavior must still be evaluated per model, sector, and energy window. The tool continues to support the ideal continuum hard-wall TI model with finite positive (A,B,M); no lattice/boundary robustness, material prediction, or all-(j) theorem is added.

## Checkpoint 026 — exact-versus-finite-difference spectral comparison (2026-12-15)

Toolkit version 0.3.0 adds an automated cross-method spectrum comparison.

### New API and CLI

- Python API: `compare_spectra(...)`.
- CLI: `spherical-ti compare`.
- The exact route scans minima of the normalized Bessel hard-wall determinant.
- The independent route computes radial finite-difference spectra over several grid sizes using the compact symmetric band Hamiltonian.
- Exact and FD levels are paired by ascending spectral index only where counts permit it.
- Outputs include exact determinant residuals, FD energies at each grid, residuals evaluated at each FD energy, finest-grid differences, and second-order Richardson differences where available.
- It reports grid-dependent level counts, exact/FD count mismatches, and agreement relative to an explicitly user-selected absolute energy tolerance.
- Partial matches are explicitly marked; the routine does not fabricate a complete one-to-one match when counts disagree.

### Verified matched benchmark

For (A=B=1), (M=4.75), (q=19), (j=1/2), parity (+1), and (R=1.5968885466001494), with energy window ([-0.3,0.3]):
- Exact determinant scan found one candidate at (E=-1.39313\times10^{-14}), residual (1.41802\times10^{-14}).
- FD grid sizes 80, 160, 320 each found one level: (3.95964\times10^{-4}), (1.00245\times10^{-4}), and (2.52191\times10^{-5}).
- The second-order Richardson estimate was (1.78992\times10^{-9}), differing from the exact candidate by (1.78993\times10^{-9}).
- At the selected tolerance (10^{-3}), the report labels the two methods as agreeing.

### Deliberate mismatch guard

A second benchmark restricts the energy window to ([-10^{-5},10^{-5}]). The exact scan finds the zero-energy candidate, while the finite-difference grids find no levels because their discretized eigenvalue lies outside that narrow interval. The report correctly returns `exact_fd_level_count_mismatch` and `level_counts_do_not_match`. This tests that the comparison engine does not force a false match.

### CI and reproducibility

The complete CI run 49466648366 passed:
- package installation, 13 package tests, CLI validation, convergence benchmark and spectral-comparison benchmark on Python 3.10, 3.11 and 3.12;
- historical ZIP extraction and package overlay;
- original core tests 16/16 and upgrade tests 10/10;
- zero-mode reproduction and confluent repeated-root audit;
- compact band-operator equivalence against the archived implementation, 32/32 cases.

Reproduce the new comparison benchmark with `python research_code/verify_toolkit_spectral_comparison.py`. Its recorded output is `research_data/toolkit_spectral_comparison_example.json`.

### Scope

This is a numerical software capability, not a new physical theorem or novelty claim. The exact determinant scan is a finite-grid local-minimum search and can miss roots. The FD spectrum is discretized. Sorted-index matching is a practical comparison convention, and the selected tolerance is a diagnostic threshold, not a rigorous error bar. The new benchmark validates one sector and model plus a mismatch guard; it does not establish global spectral completeness.



## Checkpoint 027 — multi-sector spectral comparison (2026-12-15)

Toolkit version 0.4.0 adds a batch comparison layer over the single-sector exact-versus-finite-difference workflow.

### User-facing additions

- Python API: \`compare_sector_family(model, sectors, ...)\`.
- CLI: \`spherical-ti compare-family\`, accepting explicit \`J:PARITY\` tokens.
- Each requested \`(j, parity)\` sector is evaluated independently with \`compare_spectra\`.
- Pairing remains within a sector and uses ascending spectral index only; no cross-sector assignment is attempted.
- The family summary tallies matched sectors, sectors with no levels in the selected interval, count-mismatch sectors, energy-tolerance disagreements, and aggregate candidate/level/match counts. Equal level counts do not automatically count as energy agreement.
- Duplicate sectors and malformed/non-half-integer sector specifications are rejected before numerical work.
- Per-sector reports preserve the existing warnings, count changes, partial matches, determinant residuals, and Richardson diagnostics.
- Reproducible benchmark: \`python research_code/verify_toolkit_sector_family.py\`, which writes \`research_data/toolkit_sector_family_example.json\`. The checked-in result is generated by the benchmark script (same JSON schema and deterministic benchmark date). It records two matched (j=1/2) parity sectors and two (j=3/2) sectors with no candidate in the selected window; no family count mismatches or energy-tolerance disagreements occurred. A narrow-window guard intentionally produces one exact/FD count mismatch.

### Interpretation boundary

A family-level all-counts-matched status only means that the finite-grid determinant searches and finite-difference discretizations reported compatible counts for the requested sectors and settings. It is not a certified root count, a proof of global spectral completeness, or evidence of a new physical effect. The exact scanner can miss roots; finite-difference eigenvalues remain grid-dependent; and sorted-index matching remains a numerical convention.

### Public-repository reuse note

The repository is public. The MIT license in \`LICENSE\` is explicitly scoped to authored project source and documentation. It does not grant redistribution rights over third-party software, historical archive assets, datasets, raw outputs, manuscripts, figures, or CAD/STL files. See \`CITATION.cff\` for citation metadata; check individual provenance and terms before reusing archive materials.


## Checkpoint 028 — batch zero-mode radius scans (2026-12-15)

### Benchmark result recorded

For \(A=B=1\), \(M=4.75\) (\(q=19\)), the interval \(R\in[1.45,2.10]\), 401 samples, and residual tolerance \(10^{-7}\):

- Both \(j=1/2\) parities recover \(R\approx1.5968885379621571\) and \(R\approx1.9496794404346365\).
- The corresponding residuals are \(2.41149\times10^{-8}\) and \(3.68713\times10^{-9}\).
- Both \(j=3/2\) parities return no candidate in this interval.
- The result is stored in \`research_data/toolkit_zero_mode_family_example.json\`.

The recovered radii agree with the existing \(j=1/2\) benchmark values within the test threshold. The \(j=3/2\) no-candidate output is only a finite-scan result and is not an independent absence proof.


Toolkit version 0.5.0 adds a second sector-family workflow for zero-energy radius candidates.

### User-facing additions

- Python API: \`scan_zero_mode_family(model, sectors, radius_min, radius_max, ...)\`.
- CLI: \`spherical-ti zero-mode-family\`, accepting one or more \`J:PARITY\` sector tokens.
- Each sector is scanned independently using the existing \`scan_zero_modes\` implementation; this adds batch orchestration, not a new root-finding algorithm.
- The report retains candidate radii, residuals, local grid brackets, and no-candidate statuses by sector.
- Duplicate or malformed sectors are rejected.
- Reproducible benchmark: \`python research_code/verify_toolkit_zero_mode_family.py\`, writing \`research_data/toolkit_zero_mode_family_example.json\`.

### Interpretation boundary

The family report is a compact way to inspect multiple sectors with a common radius interval and tolerance. A sector with no candidate has not been proved to lack a zero mode: the underlying search is still a finite-grid local-minimum scan and may miss narrow candidates. The batch summary must not be interpreted as a certified count or a new physical result.



## Checkpoint 029 — adaptive multiresolution determinant scans (2026-12-15)

Toolkit version 0.6.0 adds an adaptive scan strategy for the exact normalized determinant.

### Implementation

- New internal routine: \`_scan_minima_adaptive\`.
- The user-supplied \`samples\` parameter defines the base request. Unless overridden, the scout grid uses up to \(8\times(samples-1)+1\) points, capped at 200,000.
- Each detected local-minimum bracket is optimized, then contracted and re-optimized up to three times.
- Scan output records the base sample count, effective scout-grid size, total function evaluations, candidate-bracket count, local refinement count, and an explicit \`is_certified: false\` marker.
- \`scan_zero_modes\`, \`scan_energy_levels\`, \`scan_zero_mode_family\`, \`compare_spectra\`, and \`compare_sector_family\` accept adaptive/grid strategy settings. Adaptive is the default; \`grid\` preserves the previous fixed-grid method.
- CLI options: \`--strategy adaptive|grid\`, \`--max-samples\`, \`--exact-strategy adaptive|grid\`, and \`--exact-max-samples\`.
- A synthetic narrow-well regression demonstrates a case missed by the 5-point legacy scan but recovered by a 33-point adaptive scout grid. The standalone benchmark writes `research_data/toolkit_adaptive_scan_example.json` and is run by CI.

### Interpretation boundary

The adaptive method samples more densely and polishes detected minima; it is not an interval algorithm and does not prove completeness. Two roots closer than the effective resolution can still be merged or missed. Increasing \`max_samples\` costs additional determinant evaluations. The fixed-grid method remains available for reproducibility.



### Adaptive-scan validation and benchmark records

CI run **49506118881** passed on Python 3.10, 3.11, and 3.12 and passed the historical-source regression job. Each package job ran 20 unit tests.

- The narrow synthetic-well benchmark: a 5-point fixed grid returned zero candidates; the 33-point adaptive scout returned one candidate at \(x=0.12344999998130957\), with residual \(3.49\times10^{-14}\). This is one demonstrated miss/recovery case, not a completeness guarantee.
- The q=19 zero-mode family scan used a 401-point base request and 3,201 scout points. Both \(j=1/2\) parities recovered two radii, \(1.5968885469341243\) and \(1.9496794393615484\), with residuals \(9.32\times10^{-10}\) and \(1.51\times10^{-9}\). The \(j=3/2\) scans returned no candidates in \(R\in[1.45,2.10]\).
- The four-sector exact/FD comparison retained its prior count-matched outcome and narrow-window mismatch guard with the adaptive exact scan enabled.

The current outputs are checked in as:
- \`research_data/toolkit_adaptive_scan_example.json\`
- \`research_data/toolkit_zero_mode_family_example.json\`
- \`research_data/toolkit_sector_family_example.json\`



## Checkpoint 030 — resolution-stability diagnostics (2026-12-15)

Toolkit version 0.7.0 adds \`resolution_stability_study\` and the CLI command \`spherical-ti stability-study\`.

### Implementation

- The study reruns the same exact-determinant radius scan or fixed-radius energy scan over a strictly increasing sequence of adaptive scout-grid budgets.
- It records candidate counts, residuals, local brackets, function-evaluation totals, and candidate-position shifts between adjacent budgets.
- Statuses distinguish \`stable_under_refinement\`, \`candidate_count_changed_with_resolution\`, \`candidate_locations_not_stable\`, and \`no_candidates_at_any_resolution_no_absence_proof\`.
- Candidate pairing is by ascending scan coordinate, and is attempted only when adjacent counts agree.
- Default budgets are the base sample count and up to 8x and 32x refinements, capped at 200,000 scout points. Explicit budgets allow reproducible studies.
- Both radius and energy scans are supported.

### Interpretation boundary

A stable result means only that the same number of candidates was returned at the tested finite resolutions and their ordered positions changed by no more than the user-selected tolerance. A root can be missed by every grid, and close roots can be merged. An all-empty result is explicitly labelled as not proving absence. The routine is not interval arithmetic, a certified root count, or a completeness guarantee.



### Checkpoint 030 — benchmark and CI record

The q=19 reproducibility run completed successfully in CI run **49579039052**.

- Radius scan: \(A=B=1\), \(M=4.75\), \(j=1/2\), parity \(+1\), \(R\in[1.45,2.10]\). Scout-grid budgets 401, 1,601, and 3,201 each returned two candidates. The largest adjacent-budget position shift was \(2.2726003301443143\times10^{-9}\); the two highest-resolution radii were \(1.5968885469341243\) and \(1.9496794393615484\).
- Energy scan: same model and sector, fixed \(R=1.5968885466001494\), \(E\in[-0.1,0.1]\). Budgets 401 and 1,601 each returned one candidate. The largest shift was \(8.427103373069446\times10^{-16}\); the refined candidate was numerically consistent with \(E=0\).
- Both studies returned \`stable_under_refinement\` at a position tolerance of \(10^{-5}\). These are selected-window numerical stability results, not certified root counts or evidence of completeness.

CI run **49579039052** completed with all four jobs successful. The Python 3.10, 3.11, and 3.12 package jobs each passed **24/24** tests and the resolution-stability benchmark plus CLI smoke test. The historical-source job also passed its regression suites (core 16/16 and upgrades 10/10), the confluent repeated-root audit, and the finite-difference operator-equivalence check.

Full machine-readable output: \`research_data/toolkit_resolution_stability_example.json\`.


## Checkpoint 031 — signed determinant bracket validation (2026-12-15)

Toolkit version 0.8.0 adds \`signed_determinant_residual\` and \`validate_sign_change_bracket\`, exposed by the CLI command \`spherical-ti bracket-check\`.

### Mathematical domain

When the bulk dispersion discriminant is strictly negative, the two \(k^2\) roots are complex conjugates. For real \(E,A,B,M,R\), the principal square roots and spherical-Bessel factors are conjugate in pairs, so the two determinant terms satisfy \(t_2=\overline{t_1}\). Thus \(D=t_1-t_2\) is purely imaginary, and \(\operatorname{Im}D/(S\,\mathrm{sep})\) is a real signed scalar whose magnitude equals the existing normalized residual \(F\).

The signed route is deliberately restricted to this complex-conjugate branch and to relative bulk-root separation \(>10^{-5}\), matching the existing solver's non-confluent evaluation branch. Real-root and near-confluent regimes are rejected.

### Numerical validation policy

- Opposite-signed endpoint values are refined with Brent's bracketing solver.
- The result records endpoint values, the refined root, and its residual.
- A bracket without a sign change is not treated as root-free: an even-multiplicity root or other non-crossing zero may not change sign.
- This is a local numerical bracket check, not interval arithmetic or a certified global root count.



### Checkpoint 031 — bracket benchmark and CI record

The reproducibility benchmark passed in CI run **49580854108**.

For \(A=B=1\), \(M=4.75\) (\(q=19\)), \(j=1/2\), parity \(+1\):

- Radius bracket \([1.596,1.598]\): endpoint signed residuals \(-2.48777028154436\times10^{-3}\) and \(+3.091616703908547\times10^{-3}\). Brent refinement returned \(R=1.5968885466001488\), with signed residual magnitude \(1.67\times10^{-15}\).
- Radius bracket \([1.949,1.951]\): endpoint signed residuals \(+1.3798714326880139\times10^{-3}\) and \(-2.6895800715025443\times10^{-3}\). Refinement returned \(R=1.9496794386208847\), with residual magnitude \(8.69\times10^{-17}\).
- Energy bracket \([-0.1,0.1]\) at \(R=1.5968885466001494\): refinement returned \(E=-7.12\times10^{-16}\), with residual magnitude \(6.67\times10^{-16}\).
- Guard interval \([1.7,1.8]\): both signed endpoint values were positive; the routine returned \`no_sign_change_detected\` and no fabricated root.

All three selected brackets reproduce the known q=19 roots. This is local sign-change validation in the supported complex-conjugate bulk-root regime. It does not rule out even-multiplicity roots or establish completeness in any interval.

CI run **49580854108** completed successfully with all four jobs green. Package tests: **28/28** on Python 3.10, 3.11, and 3.12. Historical-source suites: core **16/16** and upgrades **10/10** passed; the confluent repeated-root audit and compact finite-difference operator-equivalence check also passed.

Full machine-readable output: \`research_data/toolkit_sign_change_bracket_example.json\`.


## Checkpoint 032 — signed-determinant conjugacy regression (2026-12-15)

Added a deterministic cross-sector regression of the signed determinant identity, with a standalone CI benchmark.

The test grid covers:
- \(j=1/2,3/2,5/2,7/2,9/2\);
- both parities;
- energies \(E\in\{-1.8,-0.4,0,0.9,1.8\}\);
- radii \(R\in\{0.9,1.6,2.8\}\);
- \(A=B=1\), \(M=4.75\) (\(q=19\)).

This produces 150 comparisons of \(|F_{\rm signed}|\) against the existing non-negative normalized residual. It tests both parity constructions and a range of orders and arguments while remaining in the declared complex-conjugate bulk-root regime. It does not extend the signed formula to real-root or confluent regimes, nor does it establish root completeness.



### Checkpoint 032 — benchmark and CI record

The 150-point conjugacy benchmark passed in CI run **49581758064**.

- Five angular-momentum values (\(j=1/2\) through \(9/2\)), both parities, five energies, and three radii were tested at \(q=19\).
- All **150/150** evaluated signed residuals had magnitudes equal to the existing normalized non-negative residual at reported floating-point precision.
- Maximum absolute magnitude difference: **0.0**; maximum relative magnitude difference: **0.0** in the script's computed double-precision values.
- Package test suites passed **29/29** on Python 3.10, 3.11, and 3.12.
- Historical-source tests passed (core **16/16**, upgrades **10/10**), along with the confluent determinant audit and finite-difference operator-equivalence regression.
- CI run **49581758064** completed successfully with all four jobs green.

This extends numerical identity coverage only within the tested q=19 complex-conjugate bulk-root regime. It does not establish the signed representation for other discriminant branches, the confluent case, or any global root-count result.

Full machine-readable output: \`research_data/signed_determinant_identity_example.json\`.


## Checkpoint 033 — automated signed sign-change scans (2026-12-15)

Toolkit version 0.9.0 adds \`scan_sign_change_candidates\` and the CLI command \`spherical-ti signed-scan\`.

### Implementation

- Samples the signed determinant on a uniform radius or energy grid, in the supported complex-conjugate bulk-root regime.
- Records exact sampled zeros and intervals whose endpoint values have opposite signs.
- Refines each sampled sign-changing interval with Brent's method.
- Reports sample count, grid spacing, function-evaluation count, bracket endpoints, refined positions, and residuals.
- Energy scans require a fixed positive radius. Radius scans are evaluated at \(E=0\).

### Interpretation boundary

The routine reports only crossings sampled by its finite grid. Two simple crossings inside a single grid cell can be missed if the endpoint signs match; even-multiplicity roots need not change sign and are not detected by this method. A no-candidate result is not proof of absence. This is a complementary route to non-negative residual-minimum scans, not interval arithmetic or a certified total root count.



### Checkpoint 033 — signed-scan benchmark and CI record

The finite-grid signed-scan benchmark passed in CI run **49583194921** for \(A=B=1\), \(M=4.75\), \(q=19\), \(j=1/2\), parity \(+1\).

- Radius scan, \(R\in[1.45,2.10]\), 801 samples: two sign-changing brackets were detected and refined to \(R=1.5968885466001494\) and \(R=1.9496794386207774\). Residuals were \(0\) and \(2.17\times10^{-13}\). The scan used 813 function evaluations, including Brent refinement.
- Energy scan, \(E\in[-0.1,0.1]\), \(R=1.5968885466001494\), 401 samples: the zero-energy root landed exactly on a grid point and was recorded as one exact sampled zero. This is distinct from a sign-changing bracket.
- Control interval \(R\in[1.7,1.8]\), 101 samples: no sampled sign change or exact grid zero was reported.

CI run **49583194921** completed with all four jobs successful. Each Python 3.10, 3.11, and 3.12 package suite passed **33/33** tests. The historical-source suites passed (core **16/16**, upgrades **10/10**), and the existing confluent determinant and finite-difference operator checks remained green.

The reported two radius candidates and one energy candidate are sampled sign-changing/exact-grid candidates. They are not a certified total root count; a finite grid can miss multiple crossings inside one cell and even-multiplicity roots.

Full machine-readable output: \`research_data/toolkit_signed_scan_example.json\`.


## Checkpoint 034 — signed-determinant multi-q validation (2026-12-16)

Extended the signed/absolute residual identity test beyond the q=19 benchmark.

The new deterministic validation covers:
- \(q\in\{1.001,1.1,2,4,19,50\}\) with \(A=B=1\), \(M=q/4\);
- \(j\in\{1/2,3/2,7/2\}\), both parities;
- three energies \(E=0,\pm0.25\sqrt{q-1}\), which stay strictly inside the complex-conjugate \(k^2\)-root regime for these normalized parameters;
- radii \(R\in\{0.8,1.7,3.0\}\).

This yields 324 magnitude-identity comparisons. An explicit near-critical case \(q=1+10^{-12}\) also verifies that the signed routine rejects the relative-root-separation region where the existing solver switches to its confluent formula.

The expanded validation checks the mathematical branch condition and numerical boundary of the signed formula; it does not extend support through \(q=1\), real-root branches, or the coincident zero-wave-number corner. It is not a root-completeness proof.



### Checkpoint 034 — multi-q benchmark and CI record

The multi-q signed-determinant benchmark passed in CI run **49729446365** (all four jobs successful).

- **324/324** signed/absolute residual comparisons passed.
- Tested \(q=\{1.001,1.1,2,4,19,50\}\), \(j=\{1/2,3/2,7/2\}\), both parities, radii \(\{0.8,1.7,3.0\}\), and energies \(E=0,\pm0.25\sqrt{q-1}\) with \(A=B=1\), \(M=q/4\).
- Maximum absolute magnitude difference: **0.0**; maximum relative magnitude difference: **0.0** in the recorded double-precision comparisons.
- Minimum relative bulk-root separation over the accepted test set: **0.054744862800052384**, comfortably above the signed evaluator's \(10^{-5}\) near-confluence cutoff.
- At \(q=1.000000000001\), the evaluator rejected the near-confluent point with the intended \`relative bulk-root separation <= 1e-5\` message.

All three package matrices passed **35/35** tests on Python 3.10, 3.11, and 3.12. The historical-source job passed core **16/16** and upgrades **10/10**, as well as the confluent determinant and finite-difference operator-equivalence checks.

Aggregate machine-readable summary: \`research_data/signed_determinant_regimes_summary.json\`. Running \`research_code/verify_signed_determinant_regimes.py\` writes the full 324-case detail file locally.



## Checkpoint 035 — three-route energy-root cross-check (2026-12-16)

Added a reproducible cross-method audit combining:
1. the adaptive non-negative determinant-minimum scan;
2. the signed determinant sign-change scan;
3. the independent radial finite-difference eigensolver.

The selected q=19 point is \(A=B=1\), \(M=4.75\), \(R=1.5968885466001494\), over \(E\in[-0.8,0.8]\). The audit covers \((j,P)=(1/2,-1),(1/2,+1),(3/2,-1),(3/2,+1)\), with finite-difference grids \(n=80,160,320\). The two j=1/2 sectors are the known zero-mode crossings; the two j=3/2 sectors are selected-window controls.

The audit reports method counts separately and compares energies only where candidates are returned by all three routes. The all-empty selected-window result for j=3/2 is not an absence proof outside that window. Finite-difference values remain discretized estimates, not exact roots.



### Checkpoint 035 — three-route benchmark and CI record

The three-route benchmark passed in CI run **49730291759** (all four jobs successful).

For \(A=B=1\), \(M=4.75\), \(q=19\), \(R=1.5968885466001494\), and \(E\in[-0.8,0.8]\):

- \(j=1/2,P=-1\): adaptive determinant root \(E=-1.0142\times10^{-15}\), signed-scan root \(E=0\), and finite-difference energies \(-3.95964\times10^{-4}\), \(-1.00245\times10^{-4}\), and \(-2.52191\times10^{-5}\) for \(n=80,160,320\).
- \(j=1/2,P=+1\): adaptive determinant root \(E=9.7220\times10^{-16}\), signed-scan root \(E=0\), and finite-difference energies \(+3.95964\times10^{-4}\), \(+1.00245\times10^{-4}\), and \(+2.52191\times10^{-5}\).
- Both \(j=3/2\) parities returned zero candidates in the selected window from all three routes and all three FD grids. This is only a selected-window cross-check, not an absence theorem.

The finest FD energy differs from the adaptive exact root by \(2.52191\times10^{-5}\) in both \(j=1/2\) parities. The FD sequence is consistent with second-order convergence toward the zero-energy crossing; it is not a rigorous error bound.

CI run **49730291759** completed successfully. Each Python 3.10, 3.11, and 3.12 package suite passed **36/36** tests. Historical-source regression passed core **16/16** and upgrades **10/10**, with the confluent determinant and FD-operator equivalence checks successful.

Aggregate machine-readable result: \`research_data/three_route_root_crosscheck_summary.json\`. Running \`research_code/verify_three_route_root_crosscheck.py\` writes the full detailed report.



## Checkpoint 036 — complex argument-principle winding diagnostic (2026-12-16)

Toolkit version 0.10.0 adds \`argument_principle_study\` and the \`spherical-ti contour-count\` command.

### Secular function and branch handling

Let \(x_i=k_i^2\), \(D(E)\) be the raw two-root hard-wall determinant, and define

\[
G(E)=\frac{D(E)}{x_2-x_1}.
\]

Swapping the two unordered characteristic roots changes the signs of both numerator and denominator, so the quotient is invariant. The diagnostic rejects contours containing or touching bulk-root coalescence points and the \(E=\pm M\) points where one \(k_i^2\) vanishes and amplitude ratios require special treatment.

### Numerical procedure

- Computes the complex secular function along a counterclockwise rectangle in the complex-energy plane.
- Estimates the winding number from wrapped phase increments between adjacent contour samples.
- Repeats the calculation at increasing points-per-side resolutions.
- Records the estimated integer at each resolution, distance from an integer, maximum phase step, minimum secular magnitude, bulk-root separation, and minimum \(|k_i^2|\).
- Returns \`stable_argument_principle_winding_count\` only when the integer agrees across tested resolutions and the numerical phase/clearance checks pass.

### Interpretation boundary

The argument principle counts zeros minus poles for an analytic function, but this implementation approximates the contour phase with finitely many samples and does not rigorously bound phase variation between points. The reported count is a numerical diagnostic, not a certified zero count. The user must choose a rectangle that excludes branch coalescence and \(k_i=0\) singularities; the API explicitly rejects detected singular points inside or on the contour.



### Checkpoint 036 — argument-principle benchmark and CI record

The q=19 contour-winding benchmark passed in CI run **49731329168** (all four jobs successful).

For \(A=B=1\), \(M=4.75\), \(R=1.5968885466001494\), with rectangle \(\operatorname{Re}E\in[-0.8,0.8]\), \(\operatorname{Im}E\in[-0.2,0.2]\), and points-per-side resolutions \(32,64,128,256\):

- \(j=1/2,P=-1\): winding sequence **[1,1,1,1]**, estimated zero count 1; finest maximum phase step \(0.0313243\) rad; contour secular-magnitude clearance ratio \(0.241743\).
- \(j=1/2,P=+1\): winding sequence **[1,1,1,1]**, estimated zero count 1; finest maximum phase step \(0.0313244\) rad; clearance ratio \(0.214388\).
- \(j=3/2,P=-1\): winding sequence **[0,0,0,0]**, estimated zero count 0; finest maximum phase step \(4.87839\times10^{-4}\) rad; clearance ratio \(0.733900\).
- \(j=3/2,P=+1\): winding sequence **[0,0,0,0]**, estimated zero count 0; finest maximum phase step \(8.26389\times10^{-4}\) rad; clearance ratio \(0.522490\).

The integers agree with the adaptive residual-minimum scan, signed crossing scan, and finite-difference results in the same selected energy window. The contour avoids the q=19 bulk-root coalescence points \(E=\pm\sqrt{4.5}\) and \(k_i=0\) points \(E=\pm4.75\).

All package jobs passed **38/38** tests on Python 3.10, 3.11, and 3.12. The historical-source job passed core **16/16**, upgrades **10/10**, the confluent-limit audit, and the finite-difference operator-equivalence check. CI run **49731329168** completed successfully with all four jobs green.

These winding sequences are stable under the four tested discretizations, but the contour phase is still sampled at finitely many points. There is no rigorous bound on phase variation between samples; the resulting counts are not certified.

Aggregate machine-readable summary: \`research_data/argument_principle_count_summary.json\`. Running \`research_code/verify_argument_principle_count.py\` writes the full per-resolution report.



## Checkpoint 037 — multi-radius argument-principle concordance (2026-12-16)

Added a sweep that checks the complex-contour winding against three independent real-axis or discretized routes:
- argument-principle winding of \(G(E)=D(E)/(k_2^2-k_1^2)\);
- adaptive minima of the non-negative exact residual;
- signed determinant crossing scan;
- independent radial finite-difference levels at \(n=80,160,320\).

The sweep uses \(q=19\), four radii \(R\in\{1.5,1.5968885466001494,1.8,2.0\}\), four sectors \((j,P)\in\{(1/2,\pm1),(3/2,\pm1)\}\), and the energy window \([-0.9,0.9]\). The contour is \([-0.9,0.9]\times i[-0.2,0.2]\), resolved at 32, 64, 128, and 256 points per side.

The script requires the winding integer, adaptive candidate count, signed crossing count, and all three FD level counts to agree for every selected radius/sector. It matches energy positions only when these counts agree, and applies an absolute \(10^{-3}\) comparison threshold to the finest FD grid. Empty-window sectors remain bounded to the stated energy window; they are not absence proofs.



### Checkpoint 037 — multi-radius four-route benchmark and CI record

The multi-radius sweep passed in CI run **49731945510** (all four jobs successful).

- **16/16** radius/sector combinations passed: four radii, two \(j=1/2\) parities, and two \(j=3/2\) parities.
- At each radius, both \(j=1/2\) parity sectors returned one selected-window level by all four methods: argument-principle winding, adaptive non-negative residual minima, signed determinant crossing scan, and finite differences at \(n=80,160,320\).
- At each radius, both \(j=3/2\) parities returned zero levels in the selected window by all four methods.
- Every contour winding remained stable across points-per-side resolutions \(32,64,128,256\). The winding vectors were \([1,1,1,1]\) for the \(j=1/2\) cases and \([0,0,0,0]\) for the \(j=3/2\) cases.
- Exact adaptive and signed-scan energies agreed to better than \(10^{-9}\) across the eight non-empty cases. The maximum absolute difference between the finest \(n=320\) FD energies and adaptive exact roots was **\(3.51\times10^{-5}\)**.

The tested radii were \(1.5\), \(1.5968885466001494\), \(1.8\), and \(2.0\); the energy window was \([-0.9,0.9]\). The two empty j=3/2 sectors are selected-window results, not absence proofs.

CI run **49731945510** passed all four jobs. Package test suites passed **38/38** on Python 3.10, 3.11, and 3.12. Historical-source regression passed core **16/16** and upgrades **10/10**, along with the confluent determinant and finite-difference operator equivalence checks.

Aggregate machine-readable summary: \`research_data/argument_principle_sweep_summary.json\`. Running \`research_code/verify_argument_principle_sweep.py\` writes the full per-method detailed report.



## Checkpoint 038 — analytic confluent continuation for contour winding (2026-12-16)

Toolkit version 0.11.0 separates the complex divided-difference secular function from the normalized non-negative residual.

- \`_exact._confluent_divided_difference\` returns the complex limit of \(D/(x_2-x_1)\) at \(x_1=x_2\), using the same adjacent-order Bessel derivative expression as the established confluent residual.
- The argument-principle contour now uses this continuation whenever the relative bulk-root separation is \(\le10^{-5}\), avoiding cancellation and making the secular function invariant through root coalescence.
- Contours no longer reject bulk-root coalescence points. They continue to reject \(E=\pm M\), where one \(k_i^2\) vanishes and the current amplitude-ratio representation requires a separate band-edge treatment.
- New regression coverage compares the exact confluent divided difference with nearby distinct-root values and exercises an argument-principle rectangle that contains the q=1 coalescence point \(E=0\).

This extends the analytic contour domain through a removable repeated-root basis degeneracy. It does not address the coincident zero-wave-number corner, and the contour winding remains a finite-resolution numerical estimate without a rigorous phase-variation bound.



## Checkpoint 039 — remove individual square-root branch jumps (2026-12-16)

The first q=1 contour attempt correctly returned a stable integer winding of zero but failed the phase-resolution check: adjacent phase steps approached \(\pi\) along the real-negative part of the contour. This exposed a distinct branch issue not cured by dividing by the bulk-root difference alone.

For a sign flip \(k_i\mapsto-k_i\), the raw two-root determinant transforms as \(D\mapsto(-1)^{\ell_a}D\), where \(\ell_a\) is the first spherical-Bessel order in the sector. The product \((k_0k_1)^{\ell_a}\) transforms by the same factor. Therefore the contour secular function is now

\[
\widehat G(E)=\frac{D(E)}
{(k_1^2-k_0^2)(k_0k_1)^{\ell_a}}.
\]

This removes the individual principal-square-root sign changes while retaining symmetry under exchange of the two unordered bulk roots. At a repeated root, the analytic confluent divided difference is divided by \(x^{\ell_a}\), \(x=k^2\). The \(E=\pm M\) band-edge points are still excluded.

Numerical diagnosis at q=1, \(R=1.5\), \(E\)-rectangle \([-0.1,0.1]\times i[-0.05,0.05]\), sector \((j,P)=(1/2,-1)\):
- Before the Bessel-order factor, the maximum adjacent phase step was \(3.13968\) rad at 256 points per side.
- After the factor, the maximum phase steps at 32, 64, 128, and 256 points per side are approximately \(0.02128\), \(0.01064\), \(0.00532\), and \(0.00266\) rad.
- The winding stays zero at each resolution, consistent with the selected q=1 small-window no-zero result.

Added an explicit regression for this phase continuity and bumped the package to 0.12.0. This is a numerical branch-regularity check; the contour winding is still not certified because finite sampling has no rigorous phase-variation bound.



## Checkpoint 040 — q=1 contour branch regularity and final CI (2026-12-16)

The branch-independent secular-function correction in toolkit **0.12.0** passed CI run **49748546724**.

At q=1 (\(A=B=1,M=0.25\)), \(R=1.5\), and rectangle \([-0.1,0.1]\times i[-0.05,0.05]\), the contour contains the repeated bulk-root point \(E=0\). All four tested sectors have winding sequence \([0,0,0,0]\) over 32, 64, 128, and 256 points per side. The finest maximum phase steps were:
- \(j=1/2,P=-1\): \(2.66036\times10^{-3}\) rad;
- \(j=1/2,P=+1\): \(6.16510\times10^{-5}\) rad;
- \(j=3/2,P=-1\): \(2.58454\times10^{-5}\) rad;
- \(j=3/2,P=+1\): \(2.62845\times10^{-3}\) rad.

The q=19 argument-principle count and the 16-case four-route radius sweep were rerun with the corrected branch-independent function. Their winding sequences and candidate counts are unchanged. For the q=19 single-window benchmark, the finest phase steps are \(0.0312690\), \(0.0313244\), \(0.000430820\), and \(0.000712351\) rad for the four \((j,P)\) sectors in report order.

CI run **49748546724** completed with all four jobs successful:
- Package tests: **41/41** on Python 3.10, 3.11, and 3.12.
- Historical-source tests: core **16/16**, upgrades **10/10**.
- Confluent determinant, finite-difference operator equivalence, q=1 contour regularity, q=19 argument-principle count, and multi-radius four-route sweep all passed.

Updated summary files:
- \`research_data/confluent_argument_principle_summary.json\`
- \`research_data/argument_principle_count_summary.json\`
- \`research_data/argument_principle_sweep_summary.json\`

The argument-principle outputs remain numerical winding estimates, not certified root counts. The contour phase is sampled at finitely many points and has no rigorous inter-sample phase-variation bound. The q=1 no-zero result in this small rectangle is consistent with the historical analytic result; it is not a new theorem.



---

## Repository integration correction — 2026-12-16

The current GitHub `main` branch now incorporates the research checkpoint containing the installable `superatom_ti` toolkit, its CLI/API, research scripts, research data, audits, and CI workflow. This supersedes older checkpoint notes that described the GitHub tree as a partial bootstrap. Those notes remain as historical records of earlier repository states.

The separate `tools/superatom_audit.py` utility and its tests are also retained. Its scope is deliberately narrow: it checks internal arithmetic consistency of the archived zero-mode JSON; it does not recompute roots, establish completeness, rerun eigensolvers, or validate the scientific conclusions.

The research branch recorded a successful CI run for toolkit 0.12.0 (41 package tests per Python version across Python 3.10–3.12, plus historical core and upgrade checks). That is the branch's recorded CI evidence; integration itself must trigger a fresh workflow run on the merged commit. Do not describe the merged commit as newly tested until that run completes successfully.

The mathematical and physical limitations recorded above remain in force. In particular, global first-fold certification is limited to the documented sectors; sampled argument-principle winding values are not certified counts; the ideal hard-wall model does not establish robustness in a realistic material; and novelty beyond the published spherical hard-wall spectrum remains unresolved.


---

## CI and prior-art update — 2026-12-17

### Fresh main-branch validation

The main branch push workflow was extended to execute the interval-certified global first-fold verifier preserved in research_code/verify_global_first_fold_l0_to_l4.py.gz. The verifier is decompressed in the workflow and run after the historical regression and confluent repeated-root checks. The historical test job explicitly installs mpmath>=1.3.0, which the interval verifier requires.

- CI run **49985903126** (run 74), tested workflow/code commit 12b4eb92059ec62cb24165f5ea71f7020e0e60fb, completed successfully.
- All four jobs passed: package tests on Python 3.10, 3.11 and 3.12, plus historical-source-tests.
- The new interval-certified first-fold audit step passed for the five documented sectors \(j=1/2,3/2,5/2,7/2,9/2\).
- The subsequent packaged finite-difference operator comparison against the archived implementation also passed.
- The preceding attempt, run **49985716776**, failed before executing the interval mathematics because mpmath was missing from the historical job environment. The dependency was added explicitly; run 74 is the successful rerun.

This is reproducibility evidence for the archived verifier on the tested environment. CI success does not independently establish the correctness of its mathematical assumptions, prove the physical model realistic, or establish novelty.

### Adjacent-order Bessel prior-art correction

Audit 020 records a more direct prior-art comparison. NIST DLMF §10.21(ix) explicitly lists zeros of \(J_0-iJ_1\) and \(J_n-iJ_{n+1}\), with references to Synolakis, MacDonald and Ikebe. Kravanja–Verlinden (2001) also directly study \(J_n\pm iJ_{n+1}\) for integer order. These sources establish that the adjacent-order combination is not itself a new equation.

The checked sources do not, on their titles/abstracts and DLMF summary alone, establish the full half-integer-order global minimization used in this project. The possible contribution is therefore restricted to the parameter map \(q_{\rm fold}=1+(x/y)^2\), its fold interpretation, and the interval-certified first-fold classification for the first five half-integer sectors, pending full-text comparison against the cited literature. Audit 016's special-function prior-art and claim-boundary sections have been corrected accordingly; Audit 020 contains the detailed scope distinctions and references.

The global certification currently documented is limited to the ideal continuum spherical hard-wall model and \(j\le9/2\). It is not a theorem for all \(j\), does not establish lattice/boundary robustness or a material-specific prediction, and does not by itself demonstrate publication-level novelty or submission readiness.


### Additional direct integer-order precedent identified

A subsequent check located Tadepalli and Synolakis (1994), “Roots of \(f(z)=J_\gamma(z)\pm iJ_{\gamma+1}(z)\) and the evaluation of integrals with cylindrical function kernels,” *Quarterly of Applied Mathematics* **52**(1), 103–112, DOI 10.1090/qam/1262322. The available abstract states that \(\gamma\) is a natural number, proves the corresponding half-plane exclusion for the two signs, and gives roots and plots for selected orders. This is earlier direct prior art than the 2001 Kravanja–Verlinden paper. It further rules out novelty claims based on integer-order half-plane location or merely calculating selected roots. Its abstract does not claim a half-integer-order theorem; the remaining question concerns the project's half-integer fold minimization and certified classification, with full-text comparison still required.
