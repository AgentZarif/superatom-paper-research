# Audit 020 — adjacent-order complex-Bessel prior art and the half-integer gap

Date: 2026-12-17  
Status: targeted literature correction; novelty remains unestablished.

## 1. Exact relation to the project equation

The spherical-Bessel fold equation used in Audits 010–018 is

\[
j_{l+1}(z)-i\,j_l(z)=0,\qquad l=0,1,2,\ldots
\]

Using

\[
j_l(z)=\sqrt{\frac{\pi}{2z}}J_{l+1/2}(z),\qquad
\nu=l+\frac12,
\]

the common prefactor cancels and the equation becomes

\[
J_{\nu+1}(z)-iJ_\nu(z)=0.
\]

Multiplication by \(i\) gives the equivalent form

\[
J_\nu(z)+iJ_{\nu+1}(z)=0.
\]

For real order, complex conjugation relates the reflected zero set of this equation to that of \(J_\nu(z)-iJ_{\nu+1}(z)\), on the corresponding principal branch. Thus the project studies a half-integer-order member of the adjacent-order Bessel-combination family. It must not be presented as a newly discovered Bessel equation.

## 2. Direct prior art for the adjacent-order combination

The NIST Digital Library of Mathematical Functions (DLMF), §10.21(ix), has a dedicated subsection titled “Zeros of \(J_0(z)-iJ_1(z)\) and \(J_n(z)-iJ_{n+1}(z)\).” It directs readers to Synolakis (1988), MacDonald (1989, 1997), and Ikebe et al. (1993). DLMF §10.75(iii) also records MacDonald's numerical tabulation of zeros of \(J_0-iJ_1\).

An especially direct earlier study is S. Tadepalli and C. E. Synolakis (1994), “Roots of \(f(z)=J_\gamma(z)\pm iJ_{\gamma+1}(z)\) and the evaluation of integrals with cylindrical function kernels,” *Quarterly of Applied Mathematics* **52**(1), 103–112, [DOI: 10.1090/qam/1262322](https://doi.org/10.1090/qam/1262322). Its available abstract explicitly takes \(\gamma\) to be a natural number, proves the corresponding upper/lower half-plane exclusion for the two sign choices, and reports roots and plots for selected orders. Therefore integer-order half-plane localization and selected root calculations are already in the literature. The abstract does not claim the same result for half-integer order.

Relevant references include:

- S. Tadepalli and C. E. Synolakis, “Roots of \\(f(z)=J_\\gamma(z)\\pm iJ_{\\gamma+1}(z)\\) and the evaluation of integrals with cylindrical function kernels,” *Quarterly of Applied Mathematics* **52**(1) (1994), 103–112, [DOI: 10.1090/qam/1262322](https://doi.org/10.1090/qam/1262322).
- C. E. Synolakis, “On the roots of \(f(z)=J_0(z)-iJ_1(z)\),” *Quarterly of Applied Mathematics* **46** (1988), 105–107.
- D. A. MacDonald, “The roots of \(J_0(z)-iJ_1(z)=0\),” *Quarterly of Applied Mathematics* **47** (1989), 375–378.
- D. A. MacDonald, “On the computation of zeroes of \(J_n(z)-iJ_{n+1}(z)=0\),” *Quarterly of Applied Mathematics* **55** (1997), 623–633.
- P. Kravanja and P. Verlinden, “On the zeros of \(J_n(z)\pm iJ_{n+1}(z)\) and \([J_{n+1}(z)]^2-J_n(z)J_{n+2}(z)\),” *Journal of Computational and Applied Mathematics* **132** (2001), 237–245, [DOI: 10.1016/S0377-0427(00)00315-0](https://doi.org/10.1016/S0377-0427(00)00315-0).

The Kravanja–Verlinden paper explicitly treats the adjacent-order combinations for integer order \(n\); its abstract discusses zero multiplicity/simplicity and numerical tables for selected integer orders. This is direct prior art for the *form of the special-function combination*, not evidence that its results already establish the half-integer-order global fold classification in this project.

The DLMF reference to these works is particularly important: the family \(J_n-iJ_{n+1}\) is not an unexplored function family. A novelty claim based on merely writing down an adjacent-order combination, computing some of its zeros, or noting their simplicity would be untenable without a more exact comparison.

## 3. What the nearby references do not establish from the material checked

Ikebe, Kikuchi, Fujishiro, Asai, Takanashi, and Harada, “The eigenvalue problem for infinite compact complex symmetric matrices with application to the numerical computation of complex zeros of \(J_0(z)-iJ_1(z)\) and of Bessel functions \(J_m(z)\) of any real order \(m\),” *Linear Algebra and its Applications* **194** (1993), 35–70, [DOI: 10.1016/0024-3795(93)90112-2](https://doi.org/10.1016/0024-3795(93)90112-2), treats two separate computational examples: the specific order-zero adjacent combination \(J_0-iJ_1\), and zeros of \(J_m\) for arbitrary real order. The arbitrary-real-order statement in the title does **not**, by itself, mean that the adjacent-order combination \(J_m-iJ_{m+1}\) was solved for arbitrary real \(m\).

B. Davies, “Complex Zeros of Linear Combinations of Spherical Bessel Functions and Their Derivatives,” *SIAM Journal on Mathematical Analysis* **4** (1973), 128–133, [DOI: 10.1137/0504014](https://doi.org/10.1137/0504014), studies combinations of spherical Bessel functions of the first and second kinds, and corresponding derivative combinations, parameterized by a real coefficient. It is relevant background on complex spherical-Bessel zeros but is not, from its stated problem, the same adjacent-order first-kind equation.

DLMF §10.21(ix) also cites Olver (1954) for asymptotic extensions, including half-integer orders, in its discussion of complex Bessel/Hankel zeros. That surrounding discussion concerns the indicated Bessel/Hankel functions and their derivatives. It should not be cited as proof that the precise adjacent-order first-kind combination at half-integer order has already been fully classified.

## 4. Narrow candidate contribution after this correction

The project's equation is therefore a member of a known adjacent-order family. The remaining candidate result is narrower and model-specific:

1. The spherical-TI zero-mode fold condition maps a zero \(z=x+iy\) to the control parameter
   \[
   q_{\mathrm{fold}}(z)=1+\left(\frac{x}{y}\right)^2.
   \]
2. The project derives a fold/pair-birth interpretation of the relevant zeros within the already-published spherical hard-wall spectrum.
3. Audit 018 reports interval-enclosed zero counts, Krawczyk isolation, and analytic tail localization that certify the global first-fold minimum for the five half-integer sectors \(j=1/2,3/2,5/2,7/2,9/2\) in the ideal continuum hard-wall model.

These statements do not establish that the resulting fold map, threshold ordering, or half-integer classification is novel relative to all existing special-function literature. The current checked sources are sufficient to correct the earlier prior-art description, but not sufficient for a positive novelty claim. In particular, the full texts and references of Synolakis, both MacDonald papers, and Kravanja–Verlinden still require a line-by-line comparison against the half-integer fold analysis.

## 5. Claim boundary and next literature gate

Do **not** claim:
- a new adjacent-order Bessel equation or a new general theory of its complex zeros;
- a new arbitrary-\(j\) spherical hard-wall spectrum;
- a global first-fold theorem for all half-integer \(j\);
- a material-specific prediction or robustness beyond the ideal hard-wall continuum model.

A defensible provisional description is: *an interval-certified, parameter-resolved classification of the first zero-energy fold for the first five angular-momentum sectors of an established spherical hard-wall topological-insulator model*, subject to a complete novelty audit.

Before submission, compare the project's order parameter \(\nu=l+1/2\), first-quadrant convention, zero-counting domain, and minimization of \(q_{\mathrm{fold}}\) against the full proofs and appendices of the references above. Establish explicitly which facts follow from existing adjacent-order zero theorems and which require new argument. A bibliography search alone cannot settle this.

## References and source locations checked

1. NIST Digital Library of Mathematical Functions, [§10.21(ix), Complex Zeros](https://dlmf.nist.gov/10.21#ix), subsection “Zeros of \(J_0(z)-iJ_1(z)\) and \(J_n(z)-iJ_{n+1}(z)\).”
2. NIST Digital Library of Mathematical Functions, [§10.75(iii)](https://dlmf.nist.gov/10.75#iii), numerical computation of complex zeros and MacDonald's tabulation.
3. P. Kravanja and P. Verlinden (2001), [DOI: 10.1016/S0377-0427(00)00315-0](https://doi.org/10.1016/S0377-0427(00)00315-0).
4. Y. Ikebe et al. (1993), [DOI: 10.1016/0024-3795(93)90112-2](https://doi.org/10.1016/0024-3795(93)90112-2).
5. C. E. Synolakis (1988), “On the roots of \(f(z)=J_0(z)-iJ_1(z)\),” *QAM* **46**, 105–107.
6. D. A. MacDonald (1989), *QAM* **47**, 375–378; and (1997), *QAM* **55**, 623–633.
7. B. Davies (1973), [DOI: 10.1137/0504014](https://doi.org/10.1137/0504014).
8. F. W. J. Olver (1954), “The Asymptotic Expansion of Bessel Functions of Large Order,” *Philosophical Transactions of the Royal Society A* **247**, 328–368, [DOI: 10.1098/rsta.1954.0021](https://doi.org/10.1098/rsta.1954.0021).
