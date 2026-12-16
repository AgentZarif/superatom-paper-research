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
The Riccati reduction and fold conditions in Audits 010 and 013 are exact. However, complex zeros of Bessel-related functions and large-order asymptotics are a mature subject. NIST DLMF §10.21(ix) points to Olver (1954) for complex-zero distributions and asymptotic extensions, including half-integer orders. Davies (1973), “Complex Zeros of Linear Combinations of Spherical Bessel Functions and Their Derivatives,” *SIAM J. Math. Anal.* 4, 128–133, analyzes complex zeros of other spherical-Bessel combinations for arbitrary integer \(\ell\). That paper is related prior art, but its abstract does not identify the exact adjacent-order first-kind combination \(j_{\ell+1}-i j_\ell\) studied here.

The targeted search did not establish whether this precise half-integer adjacent-order family, its first-quadrant root ordering, or its fold threshold sequence has already been analyzed. Failure to find an exact match is not evidence of novelty. A full bibliography-level comparison of Olver, Davies, and the contiguous-order complex-zero literature remains required.

## 6. Revised research claim boundary

The only defensible candidate contribution at this stage is a **parameter-resolved analysis of zero-energy fold thresholds and pair creation within an already-known arbitrary-\(j\) spherical hard-wall spectrum**. The new work has derived:
- the special zero-energy reduction to an adjacent-order Bessel ratio;
- an exact fold condition \(J_{\nu+1}(z)=iJ_\nu(z)\) on the selected upper-half-plane branch;
- exact local nondegeneracy and a universal square-root pair-birth coefficient;
- numerical low-u threshold sequences and finite-difference reproduction of one \(j=3/2\) pair.

What remains before even a provisional novelty claim:
1. a proof that the reported low-u fold is globally the first fold in each \(j\ge3/2\) sector;
2. a validated argument-principle or analytic zero-free-region result beyond finite sampled rectangles;
3. a rigorous large-\(j\) expansion with a remainder bound;
4. a complete search of the specific contiguous-order complex-zero literature;
5. a physical consequence that survives the known limitations of the ideal continuum hard-wall model.

Until these gates are met, this archive is not submission-ready and no PRB novelty claim is made.

## References checked

1. L. Gioia, M. G. Christie, U. Zülicke, M. Governale, and A. J. Sneyd, “Spherical topological-insulator nanoparticles: Quantum size effects and optical transitions,” *Phys. Rev. B* **100**, 205417 (2019), DOI: 10.1103/PhysRevB.100.205417; arXiv:1906.08162.
2. B. Davies, “Complex Zeros of Linear Combinations of Spherical Bessel Functions and Their Derivatives,” *SIAM J. Math. Anal.* **4** (1973), 128–133, DOI: 10.1137/0504014.
3. NIST Digital Library of Mathematical Functions, §10.21(ix), “Complex Zeros,” especially its discussion of Olver (1954).
4. F. W. J. Olver, “The Asymptotic Expansion of Bessel Functions of Large Order,” *Phil. Trans. R. Soc. A* **247** (1954), 328–368, DOI: 10.1098/rsta.1954.0021.
