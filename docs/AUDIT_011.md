# Audit 011 — bounded argument-principle check of fold zeros

Date: 2026-12-08  
Status: bounded-domain numerical completeness audit; not a global theorem.

## 1. Setup

The fold condition from Audit 010 is Sν(z)=i on the selected upper-half-plane branch, where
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

## 2. Two independent numerical counts

The first method uses SciPy Newton solves from a rectangular grid of initial seeds, retains roots inside the domain, and merges duplicate convergences. The second evaluates the change of argument of Fν along the rectangle boundary using mpmath at 50 decimal digits, with 3,000 sample points per edge. The winding number is the argument-principle zero count when the contour contains no zeros and Fν is analytic inside the rectangle.

| j | Newton roots | Argument-principle winding | First q_fold |
|---:|---:|---:|---:|
| 1/2 | 14 | 14 | 13.7596697712 |
| 3/2 | 13 | 13 | 35.4349352749 |
| 5/2 | 13 | 13 | 66.1867894391 |
| 7/2 | 12 | 12 | 105.8135593937 |

The largest absolute phase increment between neighboring contour samples remained below π in every sector: 0.3565, 1.0815, 1.8053, and 2.5288, respectively. The minimum boundary magnitudes were approximately 6.51×10⁻³, 1.41×10⁻⁵, 4.00×10⁻⁹, and 8.08×10⁻¹³. The last two contours therefore have small boundary values and deserve additional precision/resolution checks before being treated as numerically robust certificates.

The first several fold thresholds found in each sector are:

| j | first q_fold values in the rectangle |
|---:|---|
| 1/2 | 13.7597, 28.1412, 45.6585, 66.0239, 89.0307 |
| 3/2 | 35.4349, 60.0664, 88.0190, 119.2158, 153.4975 |
| 5/2 | 66.1868, 101.3202, 139.5099, 181.0294, 225.8270 |
| 7/2 | 105.8136, 151.8152, 200.3340, 252.0881, 307.1733 |

Within this specified rectangle, the first listed fold in each sector has the smallest q_fold among the counted zeros. This closes the finite-domain gap in the initial seed-based enumeration for j≤7/2.

## 3. What the check establishes and what it does not

The agreement of independent Newton enumeration and the argument-principle winding count gives a meaningful numerical completeness check for all zeros inside the chosen rectangle, for l=0,1,2,3. In particular, it rules out an additional lower-q fold hidden elsewhere inside that finite domain, subject to numerical contour accuracy.

It does not count roots outside the rectangle, and therefore does not prove that the first listed fold is globally minimal over the entire first quadrant. The very small contour magnitudes for l=5/2 and 7/2 make higher-precision and denser-contour convergence checks especially important. A next audit should enlarge the rectangle, raise precision, vary contour resolution, and verify stability of both the winding number and the sorted roots.

## 4. Reproducibility

Run from the project root:

    python research_code/complex_fold_argument_principle.py

The script writes research_data/complex_fold_argument_principle.json. It requires numpy, scipy, and mpmath. It intentionally reports a bounded-domain numerical status rather than a global completeness claim.
