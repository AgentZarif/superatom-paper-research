# Audit 019 — repair the repeated-root residual in the exact TI solver

Date: 2026-12-11  
Status: source-level defect fixed locally; regression checks passed.

## 1. Defect

The exact radial quantization helper code/ti_exact.py previously formed
\[
F=\frac{|D|}{(|t_1|+|t_2|)\,\mathrm{sep}},\qquad
\mathrm{sep}=\frac{|k_1^2-k_2^2|}{|k_1^2|+|k_2^2|},
\]
where the determinant terms are
\[
t_1=j_{l_a}(k_1R)\rho_2j_{l_b}(k_2R),\qquad
t_2=j_{l_a}(k_2R)\rho_1j_{l_b}(k_1R).
\]

At a repeated bulk root, the two columns coincide, so both D and sep vanish. The old implementation returned zero for all tested radii and angular sectors at \(A^2=4BM,E=0\). Those outputs were spurious numerical zeros: they arose from a degenerate basis, not a physical boundary eigenstate.

Audit 012 already established analytically that at the critical equality the correct boundary determinant is a nonzero adjacent-order modified-Bessel Wronskian. This audit repairs the general exact-solver residual so the code respects the confluent limit.

## 2. Confluent divided difference

Set \(x=k^2\), \(f_a(x)=j_{l_a}(\sqrt{x}R)\), and \(f_b(x)=j_{l_b}(\sqrt{x}R)\). The two-root determinant is
\[
D(x_1,x_2)=f_a(x_1)\rho(x_2)f_b(x_2)-f_a(x_2)\rho(x_1)f_b(x_1).
\]

Its divided-difference limit is
\[
\lim_{x_2\to x_1=x}\frac{D(x_1,x_2)}{x_2-x_1}
=f_a\rho'f_b+f_a\rho f_b'-f_a'\rho f_b.
\]

The derivatives are with respect to x, using
\[
\frac{d}{dx}j_l(\sqrt{x}R)=\frac{R}{2\sqrt{x}}j_l'(\sqrt{x}R).
\]

For case 1, \(\rho=(E-M+Bx)/(A\sqrt{x})\), hence
\[
\rho'=\frac{Bx-E+M}{2A x^{3/2}}.
\]
For case 2, \(\rho=(M-Bx-E)/(A\sqrt{x})\), hence
\[
\rho'=\frac{E-M-Bx}{2A x^{3/2}}.
\]

The implementation evaluates this limit in the _confluent_F helper. It also preserves the continuous limit of the original normalization whenever \(f_a\rho f_b\ne0\):
\[
\lim_{x_2\to x_1=x}\frac{(|t_1|+|t_2|)\,\mathrm{sep}}{|x_2-x_1|}
=\frac{|f_a\rho f_b|}{|x|}.
\]
Thus the confluent residual is the absolute divided difference multiplied by \(|x|/|f_a\rho f_b|\). At a point where this common factor vanishes, the old normalized residual diverges; the implementation returns a large finite sentinel rather than a false zero.

## 3. Stable branch selection

The solver now switches to the confluent divided-difference calculation whenever the relative root separation is at most \(10^{-5}\). This is deliberately wider than exact floating-point equality: it avoids subtractive cancellation in \(t_1-t_2\) as the roots approach each other. The divided difference is symmetric about the mean root, so the approximation error is second order in the root separation.

The original two-root formula remains unchanged outside this narrow coalescence region.

## 4. Regression coverage

The new script research_code/verify_confluent_ti_exact_limit.py tests:
- \(A=B=1,M=1/4,E=0\), i.e. \(q=4BM/A^2=1\);
- \(j=1/2,3/2,5/2,7/2,9/2,11/2\);
- both parity sectors;
- radii \(R=0.1,0.7,1.7,3.2,5,9\);
- 72 exact-equality cases and 1,008 continuity comparisons as \(q\to1^-\) and \(q\to1^+\), using offsets from \(10^{-3}\) down to \(10^{-11}\).

All equality residuals are finite and strictly positive. Their observed range is [0.1413838904, 0.4999871799]. The maximum absolute differences between the two-root result and the equality value scale linearly with the chosen \(|q-1|\); the maximum differences are:

| \(|q-1|\) | Maximum absolute difference |
|---:|---:|
| \(10^{-3}\) | \(5.00351\times10^{-4}\) |
| \(10^{-5}\) | \(5.00312\times10^{-6}\) |
| \(10^{-7}\) | \(5.00316\times10^{-8}\) |
| \(10^{-9}\) | \(5.19679\times10^{-10}\) |
| \(10^{-11}\) | \(6.23068\times10^{-12}\) |

This shows continuity through the critical equality from both sides, over the tested sectors, parities, and radii.

The regression rerun after the source modification also passed the original suites:
- python code/tests.py: **16/16 passed**;
- python code/tests_upgrades.py: **10/10 passed**.

## 5. Scope and limitations

This fix addresses the repeated-root normalization in the exact residual. It does not rewrite the full energy solver into an explicit generalized-eigenfunction basis at every possible multiple-root configuration. The current confluent derivative requires nonzero k and A; a coincident zero-wave-number corner remains a separate band-edge singularity and raises FloatingPointError rather than being silently assigned a value.

The mathematical no-zero result at \(A^2=4BM\) comes from Audit 012's Wronskian/monotonicity argument. The new code regression is a numerical consistency check of the residual implementation, not a substitute for that proof.

## 6. Reproducibility

Run from the project root:

    python research_code/verify_confluent_ti_exact_limit.py

The script writes research_data/confluent_ti_exact_limit_check.json. Dependencies are numpy and scipy, already included in requirements.txt.
