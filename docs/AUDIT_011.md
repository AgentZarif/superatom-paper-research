# Audit 011 — bounded argument-principle check of fold zeros

Date: 2026-12-09  
Status: independently rerun bounded-domain numerical zero-count audit; not interval-certified and not a global theorem.

## 1. Setup

The fold condition from Audit 010 is S_nu(z)=i on the selected upper-half-plane branch, where
\[
S_\nu(z)=\frac{J_{\nu+1}(z)}{J_\nu(z)},\qquad \nu=l+\frac12.
\]
Away from zeros of the denominator, this is equivalent to
\[
F_\nu(z)=J_{\nu+1}(z)-iJ_\nu(z)=0.
\]
A zero z=x+iy in the first quadrant corresponds to a fold ray with
\[
c=\frac{y}{x},\qquad u=x,\qquad q_{\rm fold}=1+\frac{x^2}{y^2}.
\]

The finite domain checked here is the open rectangle
\[
10^{-3}<\operatorname{Re}z<45,\qquad 10^{-3}<\operatorname{Im}z<5.
\]
Since j_l(z)=sqrt(pi/(2z))J_(l+1/2)(z), and the square-root factor is analytic and nonzero on this rectangle, the zeros can equivalently be counted using the spherical-Bessel combination j_(l+1)(z)-i j_l(z).

## 2. Corrected recurrence and independent numerical counts

The first version of the numerical audit used direct complex-order Bessel evaluations. To improve speed and avoid fragile calculations, the rerun evaluates the equivalent spherical-Bessel combination using the integer-order recurrence
\[
j_0(z)=\frac{\sin z}{z},\qquad
j_1(z)=\frac{\sin z}{z^2}-\frac{\cos z}{z},\qquad
j_{l+1}(z)=\frac{2l+1}{z}j_l(z)-j_{l-1}(z).
\]
The recurrence was checked against SciPy's spherical-Bessel implementation at candidate roots. The upward recurrence in the committed script uses the correct index range; an earlier draft advanced one order too far and was discarded.

Two independent numerical methods were then compared:
1. An 80-decimal-digit mpmath evaluation of the change of argument around the rectangle boundary, sampled at five resolutions (250, 500, 1,000, 2,000 and 4,000 points per edge).
2. A dense multi-start SciPy Newton search (0.5 spacing in the real seed coordinate and 0.2 in the imaginary seed coordinate), with convergence and in-domain residual checks.

| j | Newton roots | Winding at all five resolutions | Minimum boundary |F| | Maximum phase step at 4,000/edge |
|---:|---:|---:|---:|---:|
| 1/2 | 14 | 14, 14, 14, 14, 14 | 1.21523e-3 | 0.01423 |
| 3/2 | 13 | 13, 13, 13, 13, 13 | 4.71310e-4 | 0.70170 |
| 5/2 | 13 | 13, 13, 13, 13, 13 | 1.33314e-7 | 1.40629 |
| 7/2 | 12 | 12, 12, 12, 12, 12 | 2.69344e-11 | 2.11059 |

All finest-resolution phase increments are below pi, and the winding integers are stable over the five contour resolutions. The contour minimum for j=7/2 is small, so its result is numerically more delicate than the lower sectors; the 80-digit arithmetic and resolution stability are useful checks but are not interval certification.

The first five fold thresholds in each sector are:

| j | First five q_fold values inside the rectangle |
|---:|---|
| 1/2 | 13.7596698, 28.1412095, 45.6584808, 66.0239038, 89.0307267 |
| 3/2 | 35.4349353, 60.0664290, 88.0190478, 119.2157610, 153.4974622 |
| 5/2 | 66.1867894, 101.3202467, 139.5099443, 181.0293775, 225.8270333 |
| 7/2 | 105.8135594, 151.8151924, 200.3339550, 252.0881391, 307.1732795 |

Within this specified rectangle, the first fold listed in each sector has the smallest q_fold among the counted zeros.

## 3. What the check establishes and what it does not

Agreement between a high-precision sampled argument-principle winding count and a dense independent Newton enumeration is meaningful evidence that the listed roots exhaust the zeros in this finite rectangle for l=0,1,2,3. It therefore supports the claim that no additional lower-q fold is hidden elsewhere inside this particular rectangle, subject to the numerical contour evaluation.

It is not a formally certified zero count: the contour phase was sampled rather than enclosed with interval arithmetic, and the small minimum boundary value for j=7/2 is a warning. It does not count roots outside the rectangle and does not prove global first-fold minimality over the whole first quadrant. A rigorous next step would use interval enclosures for the boundary image or a validated argument-principle computation, then expand the rectangle.

## 4. Reproducibility

Run from the project root:

    python research_code/complex_fold_argument_principle.py

The script writes research_data/complex_fold_argument_principle.json. It requires numpy, scipy and mpmath. It uses 80 decimal digits for contour values and writes the per-sector roots and winding convergence into the JSON output.
