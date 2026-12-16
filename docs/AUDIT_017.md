# Audit 017 — global first-fold proof for j = 1/2, 3/2, 5/2

Date: 2026-12-09  
Status: interval-enclosed zero counts and Krawczyk root isolation for the first three angular sectors; no claim for j >= 7/2.

## 1. Result

For the ideal continuum spherical topological-insulator Hamiltonian
\[
H=(M-Bk^2)\tau_z+A\tau_x(\boldsymbol{\sigma}\cdot\mathbf{k}),
\]
with \(A,B,M>0\), hard-wall boundary, and
\[
q=\frac{4BM}{A^2}>1,
\]
the first-quadrant fold equation in the \(j=l+1/2\) sector is
\[
F_l(z)=j_{l+1}(z)-i\,j_l(z)=0,\qquad z=x+iy,\quad x,y>0,
\]
and the corresponding fold parameter is
\[
q_{\rm fold}(z)=1+\left(\frac{x}{y}\right)^2.
\]

This audit establishes that the globally smallest \(q_{\rm fold}\) in each of the sectors \(l=0,1,2\) is the previously reported low-\(u\) fold:
\[
\begin{array}{c|c|c}
j & q_* & (x_*,y_*)\\ \hline
1/2 & 13.759669771176105\ldots
& (3.73074464282712727845\ldots,\;1.04442150780652192798\ldots)\\
3/2 & 35.434935274891596\ldots
& (5.07797740029974594526\ldots,\;0.86534866536300020935\ldots)\\
5/2 & 66.186789439151949\ldots
& (6.33999761867284465425\ldots,\;0.78525244777659244526\ldots)
\end{array}
\]

This is a global first-fold result for these three sectors within the stated continuum hard-wall model, not a new arbitrary-\(j\) quantization spectrum. The arbitrary-\(j\) spherical hard-wall spectrum is already in Gioia et al. (2019); see Audit 016.

## 2. Analytic tail localization

Define
\[
a_{n,m}=\frac{(n+m)!}{m!(n-m)!2^m},\qquad
P_n^\pm(z)=\sum_{m=0}^{n}(\pm i)^m a_{n,m}z^{-m}.
\]
The spherical-Hankel representation gives
\[
F_l(z)=\frac{(-i)^{l+2}e^{iz}A_l(z)+i^{l+2}e^{-iz}B_l(z)}{2z},
\]
where
\[
A_l=P_{l+1}^++P_l^+,\qquad B_l=P_{l+1}^--P_l^-.
\]
At any first-quadrant zero,
\[
e^{-2y}=\left|\frac{B_l(z)}{A_l(z)}\right|.
\]

For l=0,1,2,3 the explicit Laurent polynomials are:

| l | A_l(z) | B_l(z) |
|---:|---|---|
| 0 | \(2+i/z\) | \(-i/z\) |
| 1 | \(2+4i/z-3/z^2\) | \(-2i/z-3/z^2\) |
| 2 | \(2+9i/z-18/z^2-15i/z^3\) | \(-3i/z-12/z^2+15i/z^3\) |
| 3 | \(2+16i/z-60/z^2-120i/z^3+105/z^4\) | \(-4i/z-30/z^2+90i/z^3+105/z^4\) |

Triangle inequalities give the following lower bounds for \(|B_l/A_l|\) when \(r=|z|\ge r_0\):

| l | r_0 | lower bound \(|B_l/A_l|\) |
|---:|---:|---:|
| 0 | 1 | \((1/3)/r\) |
| 1 | 3 | \((3/11)/r\) |
| 2 | 10 | \((15/31)/r\) |
| 3 | 18 | \((20/31)/r\) |

For example, at l=2 and r>=10,
\[
|B_2|\ge 3/r-12/r^2-15/r^3\ge1.5/r,\quad
|A_2|\le2+9/r+18/r^2+15/r^3<3.1.
\]
The other rows follow from their displayed polynomials by the same triangle bounds.

If a fold has \(q_{\rm fold}\le Q\), then \(x\le y\sqrt{Q-1}\), so \(r\le\sqrt Q\,y\). Combining this with the polynomial lower bound gives
\[
e^{-2y}\ge\frac{K}{r}\ge\frac{K}{\sqrt Q\,y},
\qquad
2y\le\log\left(\frac{\sqrt Q\,y}{K}\right).
\]
Let \(y_+\) be the larger positive solution of the last equality. Every such fold must lie inside
\[
|z|\le\max(r_0,\sqrt Q\,y_+).
\]

The Q values used here are rounded **upward** from the candidate first-fold values, so the localization is conservative:

| l | Q used | r_0 | K | y_+ | radius bound | chosen quarter-disk |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 13.759670 | 1 | 1/3 | 1.357601305 | 5.035890240 | 5.1 |
| 1 | 35.434936 | 3 | 3/11 | 1.848847205 | 11.005679144 | 11.1 |
| 2 | 66.186790 | 10 | 15/31 | 1.666430761 | 13.557291469 | 14 |
| 3 | 105.813560 | 18 | 20/31 | 1.628322221 | 16.749853489 | 18 |

Thus no fold with \(q_{\rm fold}\le Q\) can occur outside the selected quarter-disk.

## 3. Removing the artificial zero at the origin

The entire auxiliary function used for the contour count is
\[
K_l(z)=z^{l+2}\left[B_l(z)+(-1)^l e^{2iz}A_l(z)\right].
\]
For \(z\ne0\),
\[
K_l(z)=2i^{-(l+2)}z^{l+3}e^{iz}F_l(z).
\]
Since \(F_l(z)=z^lG_l(z)\), define
\[
L_l(z)=\frac{K_l(z)}{z^{2l+3}}
=2i^{-(l+2)}e^{iz}G_l(z).
\]
The function L_l is entire and
\[
|L_l(0)|=\frac{2}{(2l+1)!!}.
\]

Using the convergent spherical-Bessel Taylor series and a geometric majorant for the omitted terms, the script bounds \(\sup_{|z|\le\sqrt2/10}|L_l'(z)|\). The resulting relative displacement bounds
\[
\frac{\sup|L_l'|\sqrt2/10}{|L_l(0)|}
\]
are 0.233466, 0.205180 and 0.193077 for l=0,1,2. All are strictly below 1/4. Hence L_l remains in a disk about L_l(0) that excludes zero throughout the small quarter-disk. There are no nonzero fold roots in that region.

This also handles the inner quarter-circle in the argument-principle contour: the factor \(z^{2l+3}\) contributes the exact phase change \(-(2l+3)\pi/2\); the remaining L_l phase is bounded within a disk avoiding zero.

## 4. Interval-enclosed argument-principle count

For each l=0,1,2, the contour is the positively oriented boundary of the quarter-annulus
\[
0.1<|z|<R,\qquad \Re z>0,\quad \Im z>0,
\]
with R=5.1, 11.1 and 14 respectively.

The auxiliary function has the polynomial-exponential form
\[
K_l(z)=Q_l(z)+(-1)^l e^{2iz}P_l(z),
\]
with P_l and Q_l ordinary polynomials. On each adaptive contour segment, the script computes outward interval enclosures of K_l at the segment midpoint and K_l' over a rectangle containing the segment. A segment is accepted only if
\[
\sup_{\rm segment}|K_l'(z)|\,
\frac{\text{segment length}}2
<0.95\,\inf|K_l(z_{\rm mid})|.
\]
Then the whole segment image lies in a disk centered at K_l(z_mid) whose radius is less than 0.95 of the center's modulus. This disk excludes zero, and the phase variation between its endpoints is strictly less than \(\pi\). Therefore the interval-enclosed principal endpoint argument is the continuous phase increment along that segment.

The accumulated interval winding results are:

| j | quarter-disk R | accepted outer contour cells | winding interval | unique integer |
|---:|---:|---:|---:|---:|
| 1/2 | 5.1 | 43 | [0.9999999999999999, 1.0] | 1 |
| 3/2 | 11.1 | 257 | [1.9999999999999998, 2.0] | 2 |
| 5/2 | 14 | 6,095 | [2.9999999999999996, 3.0] | 3 |

These are interval enclosures, not sampled floating-point winding sums. Because the origin disk is zero-free for the nonzero fold function, the three winding counts are exactly the numbers of nonzero first-quadrant zeros in their respective quarter-disks.

## 5. Root isolation and ordering

A Krawczyk inclusion was performed for every numerically located zero. Each box has half-width \(10^{-18}\) in both real and imaginary coordinates. The interval Krawczyk image is strictly inside its box, so each box contains exactly one zero.

The interval images of q_fold are disjoint and ordered:

| j | root index | q_fold interval |
|---:|---:|---|
| 1/2 | 1 | [13.7596697711761054398, 13.7596697711761055024] |
| 3/2 | 1 | [35.4349352748915960802, 35.4349352748915962666] |
| 3/2 | 2 | [60.0664289939187835658, 60.0664289939187838111] |
| 5/2 | 1 | [66.1867894391519488926, 66.1867894391519492659] |
| 5/2 | 2 | [101.3202466650824486068, 101.3202466650824490614] |
| 5/2 | 3 | [139.5099443214448691466, 139.5099443214448696916] |

For each sector, the number of isolated root boxes equals the interval-enclosed total zero count. Thus no other first-quadrant zero is present in the quarter-disk. The analytic tail localization excludes any zero outside that disk with q_fold at or below the first listed root's q interval. This proves that the first listed fold is the global minimum of q_fold for l=0,1,2.

## 6. Scope and remaining work

**Established in this audit:** global first-fold minimality for j=1/2, 3/2 and 5/2 in the ideal continuum spherical hard-wall model, under A,B,M>0 and q>1. Combined with Audit 013, each of these first folds is a strict nondegenerate minimum and creates its local pair of zero-energy radii with the square-root pair-birth law.

**Not established:** the interval zero count for j=7/2 and higher; a general theorem for all half-integer j; a physical consequence robust to boundary-condition changes or lattice regularization; or a new material prediction. The l=3 analytic tail bound is recorded, but the interval zero-count step is not completed.

The original hard-wall spherical spectrum and its arbitrary-j decomposition remain prior art (Gioia et al., 2019). The contribution here is the parameter-resolved first-fold classification in the first three sectors, not a new quantization equation or a new general TI spectrum.

## 7. Reproducibility

Run from the project root:

    python research_code/verify_global_first_fold_low_sectors.py

The script writes research_data/global_first_fold_low_sectors.json. It uses mpmath interval arithmetic and requires the already-listed mpmath dependency. It does not claim an interval count for l=3.
