# Audit 010 — higher-angular-momentum zero-mode folds

Date: 2026-12-08  
Status: reproducible numerical extension; not a manuscript claim.

## 1. Question and model scope

The earlier zero-mode audit reduced the j=1/2 sector to a real scalar equation. This calculation extends the same exact hard-wall determinant to j=3/2, 5/2, ..., and numerically locates low-u fold points.

This audit concerns only the continuum spherical topological-insulator model
\[
H=(M-Bk^2)\tau_z+A\tau_x(\boldsymbol{\sigma}\cdot\mathbf{k}),
\]
with A,B,M positive and a hard-wall boundary. The spherical-jellium/SOC calculation in the same archive remains a different study; no physical connection is assumed.

## 2. Reduction from the archived determinant

In the sector with orbital orders l and l+1, the archived exact solver has determinant
\[
D_l(R)=j_l(k_+R)\rho_-j_{l+1}(k_-R)
       -j_l(k_-R)\rho_+j_{l+1}(k_+R).
\]

At zero energy, define
\[
q=\frac{4BM}{A^2}>1,\quad
\alpha=\frac{A}{2B},\quad
\beta=\frac{\sqrt{4BM-A^2}}{2B}.
\]
The two wave numbers are k± = β ± iα. Substituting the archived spinor amplitude ratios gives ρ+=+i and ρ-=−i in one parity convention; the opposite parity reverses both signs and gives the same zero condition. Since the radial functions at conjugate wave numbers are conjugate,
\[
D_l(R)=0 \quad\Longleftrightarrow\quad
\operatorname{Re}\frac{j_{l+1}(k_+R)}{j_l(k_+R)}=0.
\]

Using \(j_l(z)=\sqrt{\pi/(2z)}J_{l+1/2}(z)\), put
\[
\nu=l+\frac12=j,\quad
u=\beta R,\quad
c=\frac{\alpha}{\beta}=\frac{1}{\sqrt{q-1}},\quad
z=(1+ic)u.
\]
The general zero-mode condition is therefore
\[
\boxed{g_l(c,u)=
\operatorname{Re}\left[
\frac{J_{\nu+1}((1+ic)u)}{J_\nu((1+ic)u)}
\right]=0.}
\]
This is a reformulation of the known arbitrary-j hard-wall spectrum, not a new physical secular equation.

For the numerical units A=B=1, β=√(q−1)/2 and hence u=√(q−1)R/2. In general the correct definition is u=βR.

## 3. Exact fold condition

Let \(S_\nu(z)=J_{\nu+1}(z)/J_\nu(z)\). The Bessel recurrence and differential equation imply
\[
S_\nu'(z)=1+S_\nu(z)^2-\frac{2\nu+1}{z}S_\nu(z).
\]
At a fold in u, g_l=0 and ∂u g_l=0. The first equation writes S=iy for real y. Because z=(1+ic)u,
\[
\partial_u g_l
=\operatorname{Re}[(1+ic)S_\nu'(z)]
=1-y^2.
\]
The term proportional to iy is purely imaginary, since (1+ic)/z=1/u. Thus every fold obeys
\[
\boxed{S_\nu(z)=\pm i.}
\]
The low-u branch computed here has S=+i:
\[
J_{\nu+1}(z)=iJ_\nu(z),\qquad z=(1+ic)u.
\]
The conjugate branch gives the equivalent opposite sign in the lower half-plane.

## 4. Numerically located low-u folds

The table is obtained by solving g_l=0 and ∂u g_l=0 from deterministic low-u branch seeds. q*=1+c*^{-2}. The second derivative ∂u²g_l is positive at every listed point, so each is a local minimum of g_l.

| j | c* | u* | q* | ∂u²g_l |
|---:|---:|---:|---:|---:|
| 1/2 | 0.2799498781 | 3.7307446428 | 13.7596697712 | 1.07217 |
| 3/2 | 0.1704120750 | 5.0779774003 | 35.4349352749 | 1.57543 |
| 5/2 | 0.1238568995 | 6.3399976187 | 66.1867894392 | 1.89275 |
| 7/2 | 0.0976767645 | 7.5575979610 | 105.8135593937 | 2.11707 |
| 9/2 | 0.0807956664 | 8.7466142445 | 154.1876891874 | 2.28660 |
| 11/2 | 0.0689703916 | 9.9152474521 | 211.2202826772 | 2.42051 |
| 13/2 | 0.0602098142 | 11.0684131020 | 276.8451966703 | 2.52972 |
| 15/2 | 0.0534514141 | 12.2093363209 | 351.0109253991 | 2.62095 |
| 17/2 | 0.0480749229 | 13.3402687389 | 433.6760012692 | 2.69860 |
| 19/2 | 0.0436932844 | 14.4628555974 | 524.8061774290 | 2.76571 |
| 21/2 | 0.0400521788 | 15.5783418272 | 624.3725967265 | 2.82443 |

These are candidate pair-birth thresholds on the selected low-u branch. For l≥1, this calculation does not prove that another radial branch cannot fold at a smaller q.

## 5. Determinant cross-checks and q=19 scan

For each l=0,...,10, at q=1.02q*, the script brackets the two nearby roots, converts u to R in A=B=1 units, and evaluates the original archived exact determinant function ti_exact.F for both parities. Across 22 roots and both parity sectors, the maximum normalized determinant residual is 1.41×10⁻¹³.

For the Bi2Te3-like rounded parameter ratio q=19, a sign-change scan on 0.05≤u≤80 finds two roots at j=1/2 and no sign-changing roots at j=3/2,...,21/2. A finite scan can miss tangencies or roots outside its interval; it is not a completeness proof.

## 6. Large-angular-momentum probe

The prior status records a candidate expansion for the selected first fold,
\[
z=j_{\nu,1}+w,\quad
w=\frac{1-i}{2}
+\frac{\alpha_A(1-2i)}{6\nu^{2/3}}
-\frac{1}{8\nu}+O(\nu^{-4/3}),
\]
where \(\alpha_A=2^{-1/3}|a_1|=1.855757081489\ldots\), with a1 the first negative zero of the Airy function. It predicts
\[
\nu c_\nu\to\frac12,\qquad q_*(\nu)/\nu^2\to4.
\]

The independent numerical checks give:

| l | νcν | q*/ν² |
|---:|---:|---:|
| 20 | 0.44962 | 4.94900 |
| 50 | 0.47317 | 4.46686 |
| 100 | 0.48347 | 4.27836 |
| 200 | 0.48982 | 4.16808 |
| 500 | 0.49462 | 4.08753 |

At l=500, the measured real displacement from the mean of the first two positive Bessel zeros is −2.48664×10⁻⁴, versus leading prediction −2.49750×10⁻⁴. The measured imaginary displacement is 4.94583×10⁻³, versus 4.90645×10⁻³. These are numerical checks of leading coefficients, not a uniform remainder proof.

## 7. Material-parameter screen

In the Gioia et al. parametrization, A=γ, B=γ/kΔ and M=−Δ0/2, so
\[
q=-\frac{2\Delta_0}{\gamma k_\Delta}.
\]
Their rounded Table-I values give q≈18.97 for Bi2Te3, 4.60 for Sb2Te3, 2.36 for Bi2Se3, 0.802 for HgTe, 0.078 for Pb0.81Sn0.19Se and 0.050 for Pb0.54Sn0.46Te. The Bi2Te3-like ratio lies above the j=1/2 fold and below the j=3/2 fold in this calculation. That is consistent with the already-published two-radius j=1/2 gap closing and is not a new material prediction.

## 8. Literature and novelty boundary

Gioia, Christie, Zülicke, Governale and Sneyd, Phys. Rev. B 100, 205417 (2019), DOI 10.1103/PhysRevB.100.205417, derive arbitrary-j spherical hard-wall secular equations (their Eqs. 28 and 34) and report the oscillatory size spectrum, including two Bi2Te3-like gapless radii. The arbitrary-j determinant and the known two-radius closure are prior results.

NIST DLMF §10.21(ix) points to Olver (1954), “The Asymptotic Expansion of Bessel Functions of Large Order,” DOI 10.1098/rsta.1954.0021, for complex Bessel/Hankel zero distributions and half-integer-order extensions. A broad novelty claim about half-integer complex-Bessel zero theory is therefore not justified. The specific use of the adjacent-order fold equation to tabulate hard-wall TI thresholds may warrant further investigation, but this targeted audit does not establish novelty.

NIST DLMF §10.74(vi) discusses numerical complex-zero methods and completeness safeguards including the phase principle and Rouché's theorem. A dense finite scan is not a substitute for those safeguards.

## 9. Unresolved proof obligations

- Prove or disprove that the selected low-u fold is globally the first threshold for each l≥1.
- Prove strict ordering of q*(l), or find a counterexample.
- Enumerate all fold branches and establish simplicity away from the intended double root in u.
- Establish a uniform large-l error bound for the asymptotic expansion.
- Determine whether the fold classification implies a new physical consequence beyond the known spherical hard-wall spectrum.
- Resolve the equality case A²=4BM in the separate real-root zero-mode exclusion argument.

The next mathematical target is global control of the zeros of g_l(c,u) as u ranges over (0,∞), beginning with l=1. Until that is done and the novelty comparison is expanded, the threshold sequence should be treated as a numerical candidate, not a theorem or manuscript claim.
