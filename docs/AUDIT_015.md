# Audit 015 — finite-difference confirmation of a j=3/2 crossing pair

Date: 2026-12-09  
Status: numerical higher-angular-momentum crossing reproduced; no novelty or global root-count claim.

## 1. Purpose

Audit 010 gave a numerically located low-u fold in the j=3/2 sector at q*=35.4349352749. Audit 013 established the local pair-birth law at this fold. This audit checks that the resulting zero-energy radii are also present in the archive's original radial finite-difference Hamiltonian, rather than only in the exact continuum determinant.

## 2. Parameters and exact roots

Use the dimensionless model parameters
\[
A=B=1,\qquad M=10,\qquad q=\frac{4BM}{A^2}=40.
\]
For j=3/2, l=1 and nu=3/2. The complex-root variables are
\[
c=\frac{1}{\sqrt{q-1}}=\frac{1}{\sqrt{39}},\qquad
\beta=\frac{\sqrt{q-1}}{2}=\frac{\sqrt{39}}2,\qquad
u=\beta R.
\]

The scalar equation is
\[
\operatorname{Re}\left[
\frac{J_{5/2}((1+ic)u)}{J_{3/2}((1+ic)u)}
\right]=0.
\]
The first two roots in the interval searched are
\[
u_1=4.863553928705106,\qquad
u_2=5.306564657585434.
\]
Thus
\[
R_1=1.5575838230700534,\qquad
R_2=1.6994608033329595.
\]
For R0=A/M=0.1, the corresponding size ratios are 15.5758382307 and 16.9946080333.

The archived exact determinant ti_exact.F vanishes at both radii in both parity sectors. The maximum absolute normalized determinant residual across these four checks is 2.23e-15.

## 3. Independent radial finite-difference check

The original radial Hamiltonian in ti_sphere.py was evaluated for j2=3, parity +1, and radial grid sizes n=80,100,120,160,200,240,320,400. At each n, the signed eigenvalue nearest zero was bracketed around each exact radius and its sign change was polished with Brent's method.

| n | First FD radius | Error | Second FD radius | Error |
|---:|---:|---:|---:|---:|
| 80 | 1.5574315191 | 1.52e-4 | 1.6993178328 | 1.43e-4 |
| 100 | 1.5574858623 | 9.80e-5 | 1.6993688484 | 9.20e-5 |
| 120 | 1.5575155685 | 6.83e-5 | 1.6993967344 | 6.41e-5 |
| 160 | 1.5575452701 | 3.86e-5 | 1.6994246151 | 3.62e-5 |
| 200 | 1.5575590876 | 2.47e-5 | 1.6994375852 | 2.32e-5 |
| 240 | 1.5575666170 | 1.72e-5 | 1.6994446529 | 1.62e-5 |
| 320 | 1.5575741245 | 9.70e-6 | 1.6994516998 | 9.10e-6 |
| 400 | 1.5575776082 | 6.21e-6 | 1.6994549698 | 5.83e-6 |

Both finite-difference radii converge monotonically toward the exact roots as the radial grid is refined. At the exact radii, the parity-minus finite-difference eigenvalues have the opposite sign from parity-plus in the zero-energy window; the exact determinant vanishes in both parity sectors.

## 4. Interpretation

This is an independent numerical confirmation that the j=3/2 fold creates actual zero-energy crossings of the finite spherical hard-wall TI Hamiltonian at q=40. It validates the higher-j derivation against a second discretization of the radial problem.

The result is not yet a material-specific prediction: q=40 is a dimensionless model choice, not a mapped material parameter set. The archive's spherical hard-wall spectrum is already in the literature, and the j=1/2 Bi2Te3-like crossings are prior results. The calculation does not establish global root-count completeness, robustness to other boundary conditions, or a new physical effect beyond the continuum model.

## 5. Reproducibility

Run from the project root:

    python research_code/verify_higher_j_finite_difference.py

The script writes research_data/higher_j_finite_difference_check.json. Its finite-difference roots use the archived sector Hamiltonian and the eigenvalue nearest zero in a narrow energy window.
