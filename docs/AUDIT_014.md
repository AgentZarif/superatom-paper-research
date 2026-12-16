# Audit 014 — extended-domain fold-zero enumeration

Date: 2026-12-09  
Status: independently rerun, extended finite-domain numerical count; not interval-certified and not a global theorem.

## 1. Purpose

Audit 011 counted the zeros of
\[
F_l(z)=j_{l+1}(z)-i\,j_l(z)
\]
inside \(10^{-3}<\Re z<45\), \(10^{-3}<\Im z<5\), for \(l=0,1,2,3\). This extension tests whether the first fold thresholds remain first when the real and imaginary bounds are more than doubled.

Because
\[
j_l(z)=\sqrt{\frac{\pi}{2z}}J_{l+1/2}(z),
\]
the zero set of \(F_l\) is the same as that of \(J_{\nu+1}(z)-iJ_\nu(z)\), with \(\nu=l+1/2\), throughout the rectangle (the prefactor is analytic and nonzero there).

## 2. Extended rectangle and methods

The new rectangle is
\[
10^{-3}<\Re z<100,\qquad 10^{-3}<\Im z<10.
\]

The contour winding was evaluated with mpmath at 70 decimal digits and 750, 1,500, and 3,000 sample points per edge. The spherical-Bessel values were evaluated by the explicit recurrence beginning with
\[
j_0(z)=\frac{\sin z}{z},\qquad
j_1(z)=\frac{\sin z}{z^2}-\frac{\cos z}{z}.
\]
This contour calculation was compared with a dense multi-start SciPy Newton search, using seed spacings 0.8 in the real direction and 0.3 in the imaginary direction. The Newton roots were post-checked for convergence, residual, and membership in the rectangle.

## 3. Counts and first thresholds

| \(j\) | Newton roots | Winding at 750, 1,500, 3,000 / edge | Minimum boundary \(|F|\) | Maximum phase step at finest resolution |
|---:|---:|---:|---:|---:|
| 1/2 | 31 | 31, 31, 31 | \(1.36229\times10^{-3}\) | 0.04215 |
| 3/2 | 31 | 31, 31, 31 | \(4.71310\times10^{-4}\) | 0.74962 |
| 5/2 | 30 | 30, 30, 30 | \(1.33314\times10^{-7}\) | 1.50781 |
| 7/2 | 30 | 30, 30, 30 | \(2.69344\times10^{-11}\) | 2.26514 |

The maximum phase increments remain below \(\pi\), and the winding integer is unchanged across all three resolutions in every sector. The smallest contour magnitude is again in the \(j=7/2\) sector, so it remains the numerically most delicate count.

The first five fold thresholds are unchanged from Audit 011:

| \(j\) | First five \(q_{\rm fold}\) values |
|---:|---|
| 1/2 | 13.7596698, 28.1412095, 45.6584808, 66.0239038, 89.0307267 |
| 3/2 | 35.4349353, 60.0664290, 88.0190478, 119.2157610, 153.4974622 |
| 5/2 | 66.1867894, 101.3202467, 139.5099443, 181.0293775, 225.8270333 |
| 7/2 | 105.8135594, 151.8151924, 200.3339550, 252.0881391, 307.1732795 |

In each sector, the first listed \(q_{\rm fold}\) is the minimum among the Newton roots in the extended rectangle.

## 4. What this strengthens

The bounded-domain evidence now covers:
- the original rectangle in Audit 011, with 12–14 zeros depending on sector;
- the enlarged rectangle here, with 30–31 zeros per sector;
- stable winding integers across multiple contour resolutions;
- agreement with an independent dense Newton enumeration.

Thus no additional lower-\(q\) fold was found inside the larger rectangle. The numerical evidence for the low-\(u\) threshold being first is substantially stronger than the original local-seed calculation.

## 5. Limitations

This remains a **finite-domain numerical count**, not a formal proof. The contour is sampled rather than enclosed with interval arithmetic; a phase increment below \(\pi\) at the sample points is a useful resolution check, not a rigorous bound on variation between them. The small minimum boundary value in the \(j=7/2\) sector deserves particular care. Zeros beyond \(\Re z=100\) or \(\Im z=10\) are not counted.

Consequently, this audit does not prove global first-fold minimality over the whole first quadrant, nor does it prove monotonicity of the threshold sequence for every \(l\). The next proof target is a validated argument-principle enclosure or an analytic zero-free wedge outside the counted domain.
