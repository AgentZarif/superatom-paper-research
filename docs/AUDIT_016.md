# Audit 016 — prior-art boundary and material-parameter map

Date: 2026-12-09  
Status: targeted literature comparison; novelty remains unestablished.

## 1. Exact model correspondence

The source archive studies
\[
H_{\rm archive}=(M-Bk^2)\tau_z+A\tau_x(\boldsymbol\sigma\cdot\mathbf k).
\]
Gioia et al. use
\[
H_{\rm Gioia}=
\left(\frac{\Delta_0}{2}+\frac{\gamma}{k_\Delta}k^2\right)\tau_z
+\gamma\tau_x(\boldsymbol\sigma\cdot\mathbf k).
\]
The unitary orbital rotation \(U=\tau_x\), using \(U\tau_zU^\dagger=-\tau_z\) and \(U\tau_xU^\dagger=\tau_x\), maps the second Hamiltonian to the archive form with
\[
M=-\frac{\Delta_0}{2},\qquad
B=\frac{\gamma}{k_\Delta},\qquad
A=\gamma.
\]
Consequently the archive's control parameter is exactly
\[
q=\frac{4BM}{A^2}
=-\frac{2\Delta_0}{\gamma k_\Delta}.
\]
This is not a different physical model from the 2019 spherical-TI continuum model; it is the same Hamiltonian written after a constant unitary change of orbital basis and parameter relabeling.

## 2. What is already in Gioia et al. (2019)

Gioia, Christie, Zülicke, Governale and Sneyd, *Phys. Rev. B* **100**, 205417 (2019), DOI 10.1103/PhysRevB.100.205417, derive the exact spherical hard-wall spectrum for arbitrary half-integer \(j\). Their Eqs. (21)–(28) give the propagating-wave and evanescent components and the associated secular equations for arbitrary \(j\). Their Eqs. (31)–(34) give a second secular formulation for subgap states. At zero energy, analytic continuation of those general equations contains the zero-mode condition being studied in this archive.

Their Fig. 1 explicitly plots \(j=1/2,3/2,5/2\) for Bi2Se3-like, Bi2Te3-like and Sb2Te3-like parameters. The \(j=1/2\) Bi2Te3-like branch is shown approaching zero at two radii; the \(j=3/2\) and \(j=5/2\) curves display oscillations and subband rearrangements, not zero crossings in those particular plotted material cases. Their text states that the Bi2Te3-like nanoparticle has two gapless radii, that \(j=3/2\) defines the band gap over a finite radius range, and that similar subband inversions occur at higher \(j\).

Therefore the following are **not** new claims:
- the spherical hard-wall continuum Hamiltonian or its arbitrary-\(j\) decomposition;
- the exact arbitrary-\(j\) hard-wall secular spectrum;
- the known two-radius \(j=1/2\) Bi2Te3-like gap closing;
- oscillatory finite-size spectra and higher-\(j\) subband inversions.

The current project must not describe its arbitrary-\(j\) scalar zero-mode equation as a new secular equation. It is a useful reduction of a special case of the published spectrum.

## 3. Parameter values in the cited material table

Using the rounded Table-I values of Gioia et al. and \(q=-2\Delta_0/(\gamma k_\Delta)\):

| Material | q from rounded parameters |
|---|---:|
| Bi2Te3 | 18.97436 |
| Sb2Te3 | 4.59596 |
| Bi2Se3 | 2.36364 |
| HgTe | 0.80159 |
| Pb0.81Sn0.19Se | 0.07813 |
| Pb0.54Sn0.46Te | <=0.05000 |

The last value is an upper bound because the paper lists \(k_\Delta\gtrsim0.25\,\mathrm{\AA}^{-1}\).

The numerical low-u fold thresholds from Audit 010 begin:
| j | q* |
|---:|---:|
| 1/2 | 13.75967 |
| 3/2 | 35.43494 |
| 5/2 | 66.18679 |
| 7/2 | 105.81356 |
| 9/2 | 154.18769 |

Within the six listed Table-I materials, only Bi2Te3 has q above the computed \(j=1/2\) first-fold value. No listed material has q above the computed \(j=3/2\) first-fold value. This is consistent with the \(j=1/2\)-only gaplessness shown for Bi2Te3 in Fig. 1. It is **not** a claim about every known TI material, and for \(j\ge3/2\) the status of global first-fold minimality remains open.

## 4. The q=40 example and physical interpretation

The finite-difference \(j=3/2\) example in Audit 015 uses \(q=40\), or equivalently
\[
\frac{\Delta_0}{\gamma k_\Delta}=-20.
\]
This is beyond the largest magnitude in Gioia et al.'s listed material table (Bi2Te3 has approximately \(-9.5\)). The authors also caution that for large \(|\Delta_0|/(\gamma k_\Delta)\), the fast-decaying contributions associated with remote bands can become comparable in length scale to the other evanescent components, signaling impending breakdown of the continuum-model approach. Thus the q=40 result is currently a verified mathematical-model example, **not** a validated prediction for a real material.

## 5. Special-function prior art

The reduced equation is
\[
F_\nu(z)=J_{\nu+1}(z)-iJ_\nu(z)=0,
\qquad \nu=l+\frac12.
\]
Equivalently, multiplying by \(i\) gives \(J_\nu(z)+iJ_{\nu+1}(z)=0\). For real order, conjugation relates the reflected zero set to the convention \(J_\nu(z)-iJ_{\nu+1}(z)=0\).

**Prior-art correction (2026-12-17):** Tadepalli and Synolakis (1994), DOI 10.1090/qam/1262322, directly study \\(J_\\gamma(z)\\pm iJ_{\\gamma+1}(z)\\) for natural-number \\(\\gamma\\), prove the corresponding half-plane exclusion, and report roots/plots for selected orders. NIST DLMF §10.21(ix) contains a dedicated subsection titled “Zeros of \(J_0(z)-iJ_1(z)\) and \(J_n(z)-iJ_{n+1}(z)\)” and points to Synolakis (1988), MacDonald (1989, 1997), and Ikebe et al. (1993). Kravanja and Verlinden (2001) also directly study \(J_n(z)\pm iJ_{n+1}(z)\) and a related Turán-type combination, for integer \(n\). This is direct prior art for the adjacent-order combination family; the equation itself must not be described as new.

The order distinction matters. Tadepalli–Synolakis explicitly state natural-number order; the cited integer-order adjacent-combination literature does not, from the bibliographic and abstract material checked, establish the complete half-integer-order classification needed here. Ikebe et al. (1993) treat \(J_0-iJ_1\) as one example and zeros of \(J_m\) for arbitrary real \(m\) as a separate example; the latter is not a general-real-order theorem for \(J_m-iJ_{m+1}\). Davies (1973) analyzes other spherical-Bessel combinations involving first- and second-kind functions and their derivatives, so it is related background rather than the same equation. DLMF's nearby discussion of Olver (1954) concerns complex Bessel/Hankel zeros and half-integer extensions in that context; it should not be treated as a proof of the exact adjacent-order first-kind result at half-integer order.

The remaining question is therefore not whether the adjacent-order family is known—it is—but whether the parameter map \(q_{\rm fold}=1+(x/y)^2\), its global minimum, and the interval-certified first-fold classification for \(\nu=l+1/2\) are new relative to the complete proofs and references in this literature. Audit 020 records the targeted comparison and the precise claim boundary. Failure to find an exact match is not evidence of novelty.

## 6. Revised research claim boundary

The only defensible candidate contribution is a **parameter-resolved, interval-certified classification of zero-energy first-fold thresholds and pair creation within the already-known arbitrary-\(j\) spherical hard-wall spectrum**. The project has derived the special zero-energy reduction, the exact fold condition, and a local square-root pair-birth law. Audit 018 now reports interval-enclosed global first-fold certification for \(j=1/2,3/2,5/2,7/2,9/2\) in the ideal continuum hard-wall model. This supersedes the earlier checkpoint-era statement that the higher-sector global count was still open.

The candidate claim remains narrow. It is not a new secular equation, not a new general theory of adjacent-order Bessel zeros, and not a theorem for all half-integer \(j\). Before a provisional novelty claim:
1. Compare the full texts and references of Synolakis, both MacDonald papers, Ikebe et al., and Kravanja–Verlinden against the half-integer-order fold map and global minimization; Audit 020 gives the checked bibliography and scope distinctions.
2. Extend or otherwise characterize the global first-fold result for \(j\ge11/2\), if a general angular-momentum statement is sought.
3. Establish a large-\(j\) expansion with a rigorous remainder bound if asymptotic claims are retained.
4. Identify a physical consequence robust to boundary-condition changes and lattice regularization, or explicitly keep the result as a mathematical classification of the continuum hard-wall model.

Until these gates are met, the archive is not submission-ready and makes no PRB novelty claim.


## References checked

1. L. Gioia, M. G. Christie, U. Zülicke, M. Governale, and A. J. Sneyd, “Spherical topological-insulator nanoparticles: Quantum size effects and optical transitions,” *Phys. Rev. B* **100**, 205417 (2019), DOI: 10.1103/PhysRevB.100.205417; arXiv:1906.08162.
2. B. Davies, “Complex Zeros of Linear Combinations of Spherical Bessel Functions and Their Derivatives,” *SIAM J. Math. Anal.* **4** (1973), 128–133, DOI: 10.1137/0504014.
3. NIST Digital Library of Mathematical Functions, §10.21(ix), “Complex Zeros,” especially its discussion of Olver (1954).
4. F. W. J. Olver, “The Asymptotic Expansion of Bessel Functions of Large Order,” *Phil. Trans. R. Soc. A* **247** (1954), 328–368, DOI: 10.1098/rsta.1954.0021.
