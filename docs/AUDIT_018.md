# Audit 018 — independent interval global-first-fold verification through j = 9/2

Date: 2026-12-11  
Status: clean-room rerun completed for five angular sectors. This is a result for the ideal continuum spherical hard-wall model only.

## 1. Main result

For
\[
H(\mathbf k)=(M-Bk^2)\tau_z+A\tau_x(\boldsymbol\sigma\cdot\mathbf k),
\qquad A,B,M>0,
\]
the first-quadrant fold equation in the \(j=l+1/2\) sector is
\[
F_l(z)=j_{l+1}(z)-i\,j_l(z)=0,\qquad z=x+iy,\quad x,y>0,
\]
and the dimensionless parameter at the fold is
\[
q_{\rm fold}(z)=1+\left(\frac{x}{y}\right)^2,
\qquad q=\frac{4BM}{A^2}.
\]

A new clean-room implementation independently reran the interval-enclosed argument-principle calculation, root isolation, small-origin exclusion, and analytic tail localization. It completed for \(l=0,1,2,3,4\), corresponding to \(j=1/2,3/2,5/2,7/2,9/2\).

| \(j\) | \(l\) | Interval zero count in the certified quarter-disk | Adaptive contour cells | Global first threshold \(q_*\) |
|---:|---:|---:|---:|---:|
| 1/2 | 0 | 1 | 26 | 13.75966977117610547 |
| 3/2 | 1 | 2 | 65 | 35.43493527489159617 |
| 5/2 | 2 | 3 | 189 | 66.18678943915194908 |
| 7/2 | 3 | 4 | 1,375 | 105.81355939367535423 |
| 9/2 | 4 | 7 | 18,001 | 154.18768918739940146 |

The entries in the last column are midpoints of the interval-isolated \(q_*\) enclosures. Full enclosures and all counted root boxes are retained in the compressed result file. Within each sector, the contour count equals the number of Krawczyk-isolated roots; all boxes pass strict inclusion and the \(q_{\rm fold}\) intervals are disjoint and ordered.

Combining the zero counts with the tail bounds proves that the lowest listed fold is the global minimum of \(q_{\rm fold}\) in the first quadrant for these five sectors. No theorem for all half-integer \(j\) is claimed.

## 2. Why the previous proof needed correction

An earlier draft showed that a regularized function was nonzero near the origin. That alone did not justify assigning the principal endpoint argument on the inner quarter-circle to the continuous phase increment. The missing step was an explicit bound on the total phase variation along that inner arc.

The clean-room verifier now uses an inner radius \(r=1/2\) and establishes the following phase-variation bounds:

| \(j\) | Upper bound on inner-arc phase variation (radians) |
|---:|---:|
| 1/2 | 0.9440015688 |
| 3/2 | 0.7599089479 |
| 5/2 | 0.6836840257 |
| 7/2 | 0.6420092362 |
| 9/2 | 0.6157393244 |

All are strictly below \(\pi\). This is now an explicit checked condition in the executable audit rather than an inference from zero-freeness alone.

## 3. Origin exclusion

Using the regularized spherical-Bessel series, for \(|z|\leq\sqrt2/2\) the verifier bounds
\[
\left|\frac{j_{l+1}(z)}{j_l(z)}\right|<1.
\]
But a zero of \(F_l\) away from a zero of the denominator would require this ratio to equal \(i\), whose modulus is one. Thus there are no nonzero fold roots in that disk.

The computed upper bounds for the ratio modulus are 0.271371, 0.154484, 0.107779, 0.082703, and 0.067072 for \(l=0,\ldots,4\), respectively. The small disk is therefore rigorously excluded under the series majorants used in the script.

## 4. Interval argument-principle procedure

The verifier constructs an entire auxiliary function
\[
K_l(z)=Q_l(z)+(-1)^l e^{2iz}P_l(z),
\]
whose nonzero zeros in the first quadrant coincide with those of \(F_l\). The contour is the positively oriented boundary of the quarter-annulus
\[
\frac12<|z|<R,\qquad \Re z>0,\quad \Im z>0,
\]
with \(R=5.1,11.1,14,18,30\) for \(l=0,\ldots,4\).

For every adaptive contour segment, outward interval bounds enclose \(K_l\) at the midpoint and \(K_l'\) on a rectangle containing the segment. The segment is accepted only if
\[
\sup_{\rm segment}|K_l'(z)|\,
\frac{\text{segment length}}{2}
<0.95\,\inf|K_l(z_{\rm mid})|.
\]
The full segment image then lies in a disk that excludes zero; its angular width is below \(\pi\), so the interval principal argument of the endpoint ratio is the continuous phase increment. The interval sums enclose the unique integer counts 1, 2, 3, 4, and 7.

The interval calculation uses 60 decimal digits in mpmath.iv; point root locations are refined at 80 decimal digits. The clean-room code does not depend on the old verify_global_first_fold_low_sectors.py implementation.

## 5. Analytic tail localization

At a first-quadrant fold zero, the spherical-Hankel representation gives
\[
e^{-2y}=\left|\frac{B_l(z)}{A_l(z)}\right|.
\]
For \(r=|z|\ge r_0\), exact triangle inequalities on the finite Laurent polynomials give
\[
\left|\frac{B_l(z)}{A_l(z)}\right|\geq\frac{K}{r}.
\]
The conservative constants used by the verifier are:

| \(l\) | \(r_0\) | \(K\) | Upward-rounded \(Q\) | Upper bound \(y_+\) | Certified quarter-disk radius |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1/3 | 13.759670 | 1.357602 | 5.1 |
| 1 | 3 | 3/11 | 35.434936 | 1.848848 | 11.1 |
| 2 | 10 | 15/31 | 66.186790 | 1.666432 | 14 |
| 3 | 18 | 20/31 | 105.813560 | 1.628323 | 18 |
| 4 | 30 | 25/31 | 154.187690 | 1.603054 | 30 |

For a candidate with \(q_{\rm fold}\le Q\), \(r\le\sqrt Q\,y\), and therefore
\[
2y-\log\!\left(\frac{\sqrt Q\,y}{K}\right)\leq0.
\]
For each sector the verifier uses an exact rational upper point \(y_+\), checks the left-hand side is strictly positive there with interval arithmetic, and uses its monotonicity for \(y>1/2\). This confines every candidate whose fold parameter is no greater than \(Q\) to the corresponding certified quarter-disk. The polynomial lower-bound constants are recomputed from the coefficients; the chosen \(K\) is checked to be conservative.

## 6. Krawczyk isolation and first-root ordering

Every root found in the bounded domain is enclosed in a real/imaginary box with half-width \(10^{-18}\). A Krawczyk inclusion maps strictly inside each box, proving a unique zero in that box. The total number of isolated boxes equals the interval argument-principle count in every sector. Their \(q_{\rm fold}\) enclosures are disjoint and ordered. Consequently the smallest root-box \(q_{\rm fold}\) in each sector is the smallest fold in the bounded domain.

The analytic tail localization then excludes any fold with \(q_{\rm fold}\leq Q\) outside that domain. This completes the global first-fold argument for \(j=1/2,\ldots,9/2\).

## 7. Independent finite-difference confirmation at j = 7/2

A separate numerical check was run against the archived radial finite-difference Hamiltonian at
\[
A=B=1,\quad M=32.5,\quad q=130,\quad j=7/2.
\]
The analytic Bessel-ratio equation gives
\[
R_1=1.2858295904081087,\qquad
R_2=1.377866056800972.
\]
The archived exact determinant vanishes in both parity sectors at these radii; the maximum absolute normalized residual is \(2.92\times10^{-15}\).

The original radial Hamiltonian in code/ti_sphere.py was then checked for both parities at grid sizes \(n=80,100,120,160,200,240,320,400\). Both numerical crossing radii converge monotonically toward the analytic values. At \(n=400\), their absolute errors are
\[
4.60\times10^{-6},\qquad 5.22\times10^{-6}.
\]
The parity-minus results independently reproduce the same radii, with the corresponding signed eigenvalue branches reversed.

This \(q=130\) example is a mathematical-model cross-check, not a mapped material prediction. It does not establish robustness to non-hard-wall boundaries or lattice regularization.

## 8. Full regression results

With BLAS thread counts limited to one to avoid the earlier environment stall:
- python code/tests.py: **16/16 passed**.
- python code/tests_upgrades.py: **10/10 passed**.
- python research_code/verify_zero_mode_crossings.py: completed and reproduced the two \(j=1/2\) roots against the archived determinant, with the second-root residual \(1.74\times10^{-16}\).

The stricter experimental rerun at 80 interval digits and a 0.90 contour-cell acceptance factor exceeded the current execution limit. It produced no result and is not counted as a pass. The reported proof uses the completed 60-digit interval calculation and its explicit internal checks.

## 9. Literature and claim boundary

Gioia et al. (2019) already derive the arbitrary-\(j\) spherical hard-wall spectrum for this continuum model. The present result is not a new spectrum or quantization equation. It is a parameter-resolved global first-fold classification for the first five angular sectors, with an explicit local pair-birth law from Audit 013.

The result does not prove a theorem for all \(j\), monotonicity for every \(j\), a material-specific prediction, or robustness beyond the ideal continuum hard-wall model. The \(j=7/2\), \(q=130\) numerical example is outside the parameter range of the six materials mapped in Audit 016. Novelty against the detailed contiguous-order complex-Bessel literature and a physical consequence beyond the known spherical spectrum remain open.

## 10. Reproducibility

The exact clean-room source and complete numerical results are stored as gzip-compressed files to preserve them byte-for-byte through the repository API:

- research_code/verify_global_first_fold_l0_to_l4.py.gz
- research_data/global_first_fold_l0_to_l4.json.gz
- research_code/verify_j7_2_finite_difference.py.gz
- research_data/j7_2_finite_difference_check.json.gz

From the repository root, decompress and run:

    gzip -dc research_code/verify_global_first_fold_l0_to_l4.py.gz > research_code/verify_global_first_fold_l0_to_l4.py
    python research_code/verify_global_first_fold_l0_to_l4.py
    gzip -dc research_code/verify_j7_2_finite_difference.py.gz > research_code/verify_j7_2_finite_difference.py
    python research_code/verify_j7_2_finite_difference.py

The global verifier writes research_data/global_first_fold_l0_to_l4.json; the finite-difference verifier writes research_data/j7_2_finite_difference_check.json. Both require the dependencies in requirements.txt, including mpmath>=1.3.0.
