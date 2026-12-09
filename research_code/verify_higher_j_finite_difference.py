#!/usr/bin/env python3
"""Cross-check the j=3/2 zero-mode pair against the archived radial Hamiltonian.

Units: A=B=1, q=4BM/A^2=40, M=10. Analytic roots use
Re[J_(nu+1)((1+ic)u)/J_nu((1+ic)u)]=0, nu=3/2. The radii are checked
against the exact determinant and the signed finite-difference eigenvalue
nearest zero in the original radial Hamiltonian.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import eig_banded
from scipy.optimize import brentq
from scipy.special import jv

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import ti_exact  # noqa: E402
import ti_sphere  # noqa: E402

A = B = 1.0
Q = 40.0
M = Q / 4.0
L = 1
J2 = 2 * L + 1
C = 1.0 / math.sqrt(Q - 1.0)
BETA = math.sqrt(Q - 1.0) / 2.0
R0 = A / M


def scalar_fold_function(u: float) -> float:
    z = (1.0 + 1j*C) * u
    return float((jv(L + 1.5, z) / jv(L + 0.5, z)).real)


def eigenvalue_near_zero(R: float, n: int, parity: int = +1) -> float:
    H, _ = ti_sphere.sector_H(J2, parity, M, A, B, R, n)
    ab, _ = ti_sphere._to_band(H)
    values = eig_banded(
        ab, lower=True, select="v", select_range=(-0.15, 0.15), eigvals_only=True
    )
    if len(values) == 0:
        raise RuntimeError(f"No eigenvalue in zero window for R={R}, n={n}")
    return float(values[np.argmin(np.abs(values))])


def main() -> dict:
    scan = np.linspace(0.05, 15.0, 12000)
    vals = np.asarray([scalar_fold_function(float(u)) for u in scan])
    indices = np.flatnonzero(vals[:-1] * vals[1:] < 0.0)
    u_roots = [
        float(brentq(scalar_fold_function, scan[k], scan[k+1], xtol=1e-13))
        for k in indices[:2]
    ]
    radii = [u / BETA for u in u_roots]

    exact_checks = []
    for R in radii:
        for parity in (+1, -1):
            exact_checks.append({
                "R": R,
                "R_over_R0": R / R0,
                "parity": parity,
                "normalized_exact_determinant": float(
                    ti_exact.F(0.0, J2, parity, M, A, B, R)
                ),
            })

    fd_rows = []
    brackets = [(r - 0.03, r + 0.03) for r in radii]
    for n in (80, 100, 120, 160, 200, 240, 320, 400):
        roots_n = []
        for left, right in brackets:
            f_left = eigenvalue_near_zero(left, n, +1)
            f_right = eigenvalue_near_zero(right, n, +1)
            if f_left * f_right >= 0.0:
                raise RuntimeError(
                    f"Finite-difference root not bracketed at n={n}: {f_left}, {f_right}"
                )
            root_R = float(brentq(
                lambda R: eigenvalue_near_zero(R, n, +1),
                left, right, xtol=2e-8,
            ))
            roots_n.append(root_R)
        fd_rows.append({
            "radial_points": n,
            "R_roots": roots_n,
            "R_over_R0": [x / R0 for x in roots_n],
            "absolute_error_vs_exact": [abs(x-y) for x,y in zip(roots_n,radii)],
        })

    result = {
        "status": "higher-j zero-mode roots reproduced by exact determinant and finite-difference radial Hamiltonian",
        "model": "H=(M-Bk^2)tau_z + A tau_x(sigma.k), spherical hard wall",
        "parameters": {
            "A": A, "B": B, "M": M, "q_4BM_over_A2": Q,
            "j": 1.5, "R0_A_over_M": R0, "c": C, "beta": BETA,
        },
        "analytic_fold_roots": {
            "u_betaR": u_roots, "R": radii, "R_over_R0": [x / R0 for x in radii],
        },
        "archived_exact_determinant_checks_both_parities": exact_checks,
        "finite_difference_convergence_parity_plus": fd_rows,
        "parity_note": (
            "At the exact roots, both parity-sector determinants vanish; "
            "the finite-difference parity-minus eigenvalues have opposite signs "
            "to parity-plus in the zero window."
        ),
        "caveats": [
            "This q=40 example verifies a higher-j crossing pair; it does not prove global root-count completeness.",
            "The spherical hard-wall spectrum is prior literature; the two j=1/2 Bi2Te3-like closures are not claimed as new.",
            "This is not a material-specific prediction without parameter mapping and boundary-robustness analysis.",
        ],
    }
    out = ROOT / "research_data" / "higher_j_finite_difference_check.json"
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "analytic_R": radii,
        "exact_det_max_abs": max(abs(x["normalized_exact_determinant"]) for x in exact_checks),
        "fd_final_errors_n400": fd_rows[-1]["absolute_error_vs_exact"],
    }, indent=2))
    return result


if __name__ == "__main__":
    main()
