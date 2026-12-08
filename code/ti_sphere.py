"""
ti_sphere.py
============
Spherical cluster of a band-inverted ("topological") material with spin-orbit coupling:

    H(k) = (C - D k^2) + (M - B k^2) tau_z + A tau_x (sigma . k)         [hbar = 1]

  tau = two orbital flavours of opposite parity (e.g. Bi-p / Se-p), sigma = spin.
  M B > 0 : bulk band-inverted (strong Z2 topological insulator)
  M B < 0 : trivial.      "SOC strength" s enters as  A = A1*s,  M = M0 + (M1-M0)*s
  (without SOC the two flavours do not hybridise, A=0; SOC both hybridises them and
   pushes the bands through each other -- the Bi2Se3 mechanism).

Hard-wall sphere of radius R. Because H commutes with total angular momentum J and
parity P, the problem reduces to 2-component radial problems labelled (j, P):

    u(r) = r*F(r).  Radial pieces of sigma.k between l and l+1 (kappa = j+1/2):
        D_up = i( d/dr - kappa/r ),   D_dn = i( d/dr + kappa/r )
    tau=+ component has orbital l_a with parity P=(-1)^{l_a}; tau=- has l_b = l_a +- 1.
    After a gauge choice the radial Hamiltonian is REAL SYMMETRIC:
        [[ C - D K_a + M - B K_a ,  A X          ],
         [  A X^T ,  C - D K_b - (M - B K_b)     ]]
    with K_l = -d2/dr2 + l(l+1)/r2 and X = d/dr +- kappa/r  (centred differences).

Every level (j,P,n) is (2j+1)-fold degenerate (Kramers pairs: (2j+1)/2 of them).

Z2 (0D Fu-Kane-type) indicator of the neutral sphere (all E<0 states filled):
    nu = prod_{j} (-1)^{ (2j+1)/2 * Delta N^-_{odd}(j) }
 where Delta N^-_{odd}(j) = (number of occupied levels in the odd-parity sector) minus
 its value in the trivial atomic limit (s=0).  nu=-1  <=>  odd number of Kramers pairs
 of opposite parity were exchanged between valence and conduction manifolds
 <=> band-inverted ("topological") sphere.
"""
import numpy as np


def _ops(n, R):
    h = R / (n + 1)
    r = h * np.arange(1, n + 1)
    e = np.ones(n - 1)
    D1 = (np.diag(e, 1) - np.diag(e, -1)) / (2 * h)
    D2 = (np.diag(e, 1) - 2 * np.eye(n) + np.diag(e, -1)) / h ** 2
    return h, r, D1, D2


def sector_H(j2, P, M, A, B, R, n, C=0.0, D=0.0, ops=None):
    """Real symmetric radial Hamiltonian (2n x 2n) of sector (j=j2/2, parity P=+-1)."""
    h, r, D1, D2 = ops if ops is not None else _ops(n, R)
    l = (j2 - 1) // 2
    kap = (j2 + 1) / 2.0
    if (-1) ** l == P:
        la, lb, X = l, l + 1, D1 + np.diag(kap / r)
    else:
        la, lb, X = l + 1, l, D1 - np.diag(kap / r)
    Ka = -D2 + np.diag(la * (la + 1) / r ** 2)
    Kb = -D2 + np.diag(lb * (lb + 1) / r ** 2)
    I = np.eye(n)
    Ha = (C + M) * I - (D + B) * Ka
    Hb = (C - M) * I - (D - B) * Kb
    H = np.block([[Ha, A * X], [A * X.T, Hb]])
    return H, r


def sector_eigs(j2, P, M, A, B, R, n, C=0.0, D=0.0, vecs=False, ops=None):
    H, r = sector_H(j2, P, M, A, B, R, n, C, D, ops)
    if vecs:
        w, v = np.linalg.eigh(H)
        return w, v, r
    return np.linalg.eigvalsh(H)


def bulk_gap(M, A, B, kmax=6.0, nk=4001):
    k = np.linspace(0, kmax, nk)
    return np.min(np.sqrt((M - B * k ** 2) ** 2 + (A * k) ** 2))


def default_jmax(R, M, B):
    kF = np.sqrt(max(M, 0.0) / B) if B > 0 else 0.0
    return int(1.4 * R * kF) + 5


def z2_indicator(R, M, A, B, n=None, jmax=None, C=0.0, D=0.0, h_target=0.1):
    """Returns (nu, dN_by_sector, E_gap_sphere).  nu=-1 : band-inverted."""
    if n is None:
        n = max(60, int(R / h_target))
    if jmax is None:
        jmax = default_jmax(R, M, B)
    ops = _ops(n, R)
    exponent = 0
    dN = {}
    Emin = np.inf
    for jj in range(1, int(2 * jmax) + 1, 2):         # 2j = 1,3,5,...
        for P in (+1, -1):
            w = sector_eigs(jj, P, M, A, B, R, n, C, D, ops=ops)
            nneg = int(np.sum(w < 0))
            Emin = min(Emin, np.min(np.abs(w)))
            dn = nneg - n
            dN[(jj, P)] = dn
            if P == -1:
                exponent += ((jj + 1) // 2) * dn
    nu = -1 if (exponent % 2) else +1
    return nu, dN, Emin


from scipy.linalg import eig_banded


def _to_band(H, bw=3):
    n2 = H.shape[0]
    n = n2 // 2
    perm = np.empty(n2, int)
    perm[0::2] = np.arange(n)
    perm[1::2] = n + np.arange(n)
    Hp = H[np.ix_(perm, perm)]
    ab = np.zeros((bw + 1, n2))
    for k in range(bw + 1):
        ab[k, : n2 - k] = np.diagonal(Hp, -k)
    return ab, perm


def window_levels(j2, P, M, A, B, R, n, emax, vecs=False, C=0.0, D=0.0, ops=None):
    H, r = sector_H(j2, P, M, A, B, R, n, C, D, ops)
    ab, perm = _to_band(H)
    if vecs:
        w, v = eig_banded(ab, lower=True, select='v', select_range=(1e-9, emax))
        vv = np.zeros_like(v)
        vv[perm, :] = v
        return w, vv, r
    w = eig_banded(ab, lower=True, eigvals_only=True, select='v', select_range=(1e-9, emax))
    return w


def lowest_levels(R, M, A, B, n=None, jlist=(1, 3, 5), emax=None, h_target=0.1):
    if n is None:
        n = max(60, int(R / h_target))
    if emax is None:
        emax = 1.6 * max(abs(M), 1e-3) + 3 * A / R + 0.3 + 3 * B * (np.pi / R) ** 2
    ops = _ops(n, R)
    out = {}
    for jj in jlist:
        for P in (+1, -1):
            e = emax
            for _ in range(8):
                w = window_levels(jj, P, M, A, B, R, n, e, ops=ops)
                if len(w):
                    break
                e *= 2.0
            out[(jj, P)] = np.sort(w)
    return out


def subgap_state(R, M, A, B, n=None, h_target=0.1, jlist=(1, 3, 5)):
    if n is None:
        n = max(60, int(R / h_target))
    edge = bulk_gap(M, A, B)
    lv = lowest_levels(R, M, A, B, n=n, jlist=jlist)
    best = None
    for key, w in lv.items():
        if len(w) and (best is None or w[0] < best[0]):
            best = (w[0], key)
    return dict(E_min=best[0], sector=best[1], edge=edge, in_gap=best[0] < edge, levels=lv)


def surface_weight(R, M, A, B, sector, n=None, h_target=0.1, frac=0.8):
    if n is None:
        n = max(60, int(R / h_target))
    jj, P = sector
    emax = 1.6 * abs(M) + 3 * A / R + 0.3 + 3 * B * (np.pi / R) ** 2
    w, v, r = window_levels(jj, P, M, A, B, R, n, emax, vecs=True)
    i = np.argmin(w)
    psi2 = v[:n, i] ** 2 + v[n:, i] ** 2
    psi2 /= psi2.sum()
    return float(psi2[r > frac * R].sum()), float(np.sum(psi2 * r) / R)
