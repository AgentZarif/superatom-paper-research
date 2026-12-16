# Audit 013 — exact nondegeneracy and pair-birth law at every fold

Date: 2026-12-09  
Status: exact local theorem for every nonzero first-quadrant fold; numerical validation for the selected low-u folds through \(j=11/2\). This is not a global fold enumeration.

## 1. Fold equation

For \(\nu=l+1/2\), define
\[
S_\nu(z)=\frac{J_{\nu+1}(z)}{J_\nu(z)},\qquad
g(c,u)=\operatorname{Re}S_\nu((1+ic)u),
\]
with \(c=(q-1)^{-1/2}>0\), \(u=\sqrt{q-1}\,R/2\) in the numerical units \(A=B=1\), and \(q=4BM/A^2\).

The Bessel recurrence and differential equation imply the Riccati identity
\[
S_\nu'(z)=1+S_\nu(z)^2-\frac{2\nu+1}{z}S_\nu(z).
\]
A fold satisfies \(g=0\) and \(g_u=0\). In the upper-half-plane branch these conditions are equivalent to
\[
S_\nu(z)=i,\qquad z=(1+ic)u,
\]
or \(J_{\nu+1}(z)-iJ_\nu(z)=0\).

## 2. Every such fold is nondegenerate

Let \(m=2\nu+1>0\). At a fold, the Riccati identity gives
\[
S_\nu'(z)=-\frac{im}{z}.
\]
Using \(z=(1+ic)u\),
\[
g_u=\operatorname{Re}[(1+ic)S_\nu'(z)]=0,
\]
and
\[
g_c=\operatorname{Re}[iuS_\nu'(z)]
=\frac{m}{1+c^2}>0.
\]

Differentiating the Riccati identity once more gives
\[
S_\nu''=2S_\nu S_\nu'
-m\left(\frac{S_\nu'}{z}-\frac{S_\nu}{z^2}\right).
\]
At \(S_\nu=i\), this reduces to
\[
S_\nu''(z)=\frac{2m}{z}+\frac{im(m+1)}{z^2}.
\]
Therefore
\[
\begin{aligned}
g_{uu}
&=\operatorname{Re}[(1+ic)^2S_\nu''(z)]\\
&=\frac{2m}{u}>0.
\end{aligned}
\]
The second term in \(S_\nu''\) contributes only an imaginary number after multiplication by \((1+ic)^2\). Thus **every nonzero first-quadrant solution of the fold equation is a strict, nondegenerate local minimum of \(g\)**. No numerical root table is needed for this local result.

The complex zero itself is simple as well. At a fold,
\[
S_\nu'(z)=-im/z\ne0.
\]
Also \(J_\nu(z)\ne0\): otherwise the fold equation would force \(J_{\nu+1}(z)=0\), and the recurrence would give both \(J_\nu(z)=0\) and \(J_\nu'(z)=0\) at nonzero z, contradicting uniqueness for the Bessel differential equation.

## 3. Universal square-root pair-birth law

Since \(q=1+c^{-2}\),
\[
\frac{dc}{dq}=-\frac{c^3}{2}.
\]
At the fold, the minimum value of \(g\) changes with q at the rate
\[
\frac{d g_{\min}}{dq}
=g_c\frac{dc}{dq}
=-\frac{mc^3}{2(1+c^2)}<0.
\]
The stationary point in u continues locally because \(g_{uu}>0\). Expanding about that moving minimum and solving \(g=0\) gives two nearby roots when \(q\) increases through \(q_*\). Their half-separation satisfies
\[
\boxed{
\frac{u_+-u_-}{2}
=
\sqrt{\frac{u_*c_*^3}{2(1+c_*^2)}(q-q_*)}
+o\!\left(\sqrt{q-q_*}\right)
}
\qquad(q\downarrow q_* \text{ from above}).
\]
This is an exact local coefficient for every fold root in the selected upper-half-plane branch. It generalizes the \(j=1/2\) pair-birth law from Audit 004 to all angular sectors, conditional only on being at a fold root.

## 4. Numerical validation

The script research_code/verify_general_fold_pair_birth.py independently solves the two fold equations for the selected low-u branch at \(l=0,\ldots,5\), then brackets the pair at relative parameter increments
\[
(q-q_*)/q_*\in\{10^{-4},10^{-6},10^{-8}\}.
\]
The two roots are also checked against the archive's exact hard-wall determinant for both parities.

The measured/predicted half-separation ratios are:

| j | \(10^{-4}\) | \(10^{-6}\) | \(10^{-8}\) |
|---:|---:|---:|---:|
| 1/2 | 0.99994542 | 0.99999945 | 1.00000006 |
| 3/2 | 0.99994728 | 0.99999947 | 0.99999997 |
| 5/2 | 0.99994811 | 0.99999948 | 1.00000003 |
| 7/2 | 0.99994857 | 0.99999949 | 0.99999996 |
| 9/2 | 0.99994887 | 0.99999949 | 1.00000003 |
| 11/2 | 0.99994907 | 0.99999949 | 1.00000003 |

Across all 36 local-root checks (six sectors, three q offsets, two parity signs), the maximum archived normalized determinant residual is \(1.05\times10^{-14}\). The maximum absolute ratio error across the table is \(5.46\times10^{-5}\), occurring at the largest offset \(10^{-4}\); the ratios converge to one as the offset shrinks.

## 5. What this establishes and what remains open

Established: every nonzero fold root is simple in the complex z-plane, is a strict local minimum in u, and creates a local pair of zero-radius roots as q increases. The leading square-root coefficient is explicit.

Not established: that the numerically selected low-u fold is globally the first threshold for \(l\geq1\); complete enumeration of all fold roots in the first quadrant; strict ordering of all threshold sequences with l or radial index; or a new physical prediction beyond the known spherical hard-wall spectrum.

This local theorem is an exact structural result, but does not by itself clear a PRB novelty claim. Audit 010 contains the candidate higher-j threshold table; Audit 011's bounded argument-principle counts remain pending independent rerun.
