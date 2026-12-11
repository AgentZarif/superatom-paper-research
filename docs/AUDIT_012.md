# Audit 012 — confluent zero-mode determinant at the critical equality

Date: 2026-12-09  
Status: analytic exclusion proof for the ideal continuum hard-wall model; numerical limit checks included.

## 1. Question

The original audit established zero-mode exclusion for the strict real-decay-root regime \(A^2>4BM\), corresponding to \(q=4BM/A^2<1\), under \(A,B,M>0\). The equality \(A^2=4BM\) was left unresolved because the two roots of the bulk dispersion coincide and the ordinary two-column determinant becomes degenerate.

This audit treats that equality with the required confluent radial basis.

## 2. Coalescing decay roots

At zero energy, the bulk dispersion factorizes after writing \(k=ip\):
\[
(Bp^2-Ap+M)(Bp^2+Ap+M)=0.
\]
For \(A^2>4BM\), the two positive decay parameters are
\[
p_\pm=\frac{A\pm\sqrt{A^2-4BM}}{2B}.
\]
At \(A^2=4BM\), they coalesce at
\[
p_0=\frac{A}{2B}=\sqrt{\frac MB}.
\]
Write
\[
p_\pm=p_0\pm\delta,\qquad
\delta=\frac{\sqrt{A^2-4BM}}{2B}.
\]

In the archived spinor convention, the zero-energy amplitude ratio on these positive-decay branches is \(\rho=+i\) or \(\rho=-i\), with the signs exchanged for the opposite parity convention. These factors are constant on the two roots: the relation \(Bp_\pm^2-Ap_\pm+M=0\) gives \(Bp_\pm^2+M=Ap_\pm\).

Thus, apart from nonzero phase and spinor prefactors, the real-decay-root boundary determinant in a sector with adjacent orbital orders \(l_a,l_b\) is
\[
D(\delta)=
i_{l_a}(p_+R)i_{l_b}(p_-R)
-i_{l_a}(p_-R)i_{l_b}(p_+R),
\]
where \(i_l\) denotes the modified spherical Bessel function.

The two columns coincide at \(\delta=0\). Their difference quotient supplies the missing generalized radial solution: differentiating a regular radial solution with respect to its repeated characteristic parameter produces the second independent solution of the squared radial factor. The physically relevant critical determinant is therefore the confluent limit \(D(\delta)/(p_+-p_-)\), not the unnormalised determinant evaluated with two identical columns.

## 3. Confluent determinant

Put \(x=p_0R\), \(f(x)=i_{l_a}(x)\), and \(g(x)=i_{l_b}(x)\). Taylor expansion at \(\delta=0\) gives
\[
\lim_{\delta\to0}\frac{D(\delta)}{p_+-p_-}
=R\bigl[f'(x)g(x)-f(x)g'(x)\bigr].
\]

For the parity sector with \((l_a,l_b)=(l,l+1)\), define
\[
r_l(x)=\frac{i_{l+1}(x)}{i_l(x)}
=\frac{I_{l+3/2}(x)}{I_{l+1/2}(x)}.
\]
Then
\[
\begin{aligned}
W_l(x)
&=R\left[i_l'(x)i_{l+1}(x)-i_l(x)i_{l+1}'(x)\right]\\
&=-R\,i_l(x)^2 r_l'(x).
\end{aligned}
\]

The modified spherical Bessel function \(i_l(x)\) is positive for \(x>0\). Watson's classical monotonicity theorem states that \(I_{\nu+1}(x)/I_\nu(x)\) is strictly increasing for \(x>0\) when \(\nu\geq-1/2\). A modern review explicitly records this result and its order range (Yang and Tian, 2022, citing Watson). Here \(\nu=l+1/2\geq1/2\), so \(r_l'(x)>0\) and
\[
W_l(x)<0\qquad (R>0).
\]

For the opposite parity sector, \((l_a,l_b)=(l+1,l)\), the Wronskian is exactly \(-W_l(x)>0\). Therefore neither parity-sector confluent determinant can vanish at any positive radius.

## 4. Theorem

**Critical-equality exclusion.** For the continuum Hamiltonian
\[
H(\mathbf k)=(M-Bk^2)\tau_z+A\tau_x(\boldsymbol\sigma\cdot\mathbf k)
\]
with \(A,B,M>0\) and the spherical hard-wall boundary condition, the zero-energy boundary determinant has no nontrivial solution at any radius when
\[
A^2=4BM.
\]

Combined with the strict real-root exclusion in Audit 001, this closes the zero-mode exclusion statement throughout \(A^2\geq4BM\) (equivalently \(q\leq1\)), subject to the same model and positivity assumptions.

## 5. Numerical divided-difference check

The verification script research_code/verify_critical_equality_limit.py compares the analytic Wronskian with the two-root determinant divided by \(p_+-p_-\), as the relative root separation decreases.

Test coverage:
- orders \(l=0,1,2,5,10\);
- radii \(R=0.1,1,2,5,10\);
- relative root splits \(10^{-2},10^{-3},10^{-4},10^{-5}\);
- positivity of the ratio derivative sampled at 400 logarithmically spaced points for every \(l=0,\ldots,12\).

The maximum relative error between the divided difference at relative split \(10^{-5}\) and the Wronskian was \(9.96\times10^{-10}\). All sampled ordered Wronskians were negative and all reversed Wronskians positive. These numerical checks validate the limiting algebra and implementation; the strict sign is supplied analytically by the cited monotonicity theorem.

## 6. Concrete software defect identified and subsequent repair

The original implementation of code/ti_exact.py normalized its determinant by the separation of the two bulk roots. At exact equality that separation is zero and the raw determinant is also zero because the two columns coincide. The original implementation therefore returned zero for every tested radius and sector. This output was a basis-degeneracy artifact, not a physical zero mode.

**This defect has since been repaired.** Audit 019 documents the confluent divided-difference implementation now present in code/ti_exact.py. The solver switches to that limit when the relative root separation is at most 1e-5, preserving continuity as the roots merge and avoiding cancellation in the two-term determinant. The dedicated regression script research_code/verify_confluent_ti_exact_limit.py checks both parities and j=1/2 through 11/2, and approaches q=1 from either side. Thus the warning above describes the pre-repair implementation, not the current committed source.

## 7. Literature note and scope

Yang and Tian, “Convexity of ratios of the modified Bessel functions of the first kind with applications,” Revista Matemática Complutense (2022), report Watson's monotonicity result for \(I_{\nu+1}/I_\nu\) on \((0,\infty)\) for \(\nu\geq-1/2\). This audit uses that established inequality; it does not claim a new Bessel-ratio theorem.

The result is a mathematical completion of a boundary case for the archive's ideal spherical hard-wall model. It does not establish robustness for non-hard-wall boundaries, lattice regularizations, disorder, or material-specific systems.
