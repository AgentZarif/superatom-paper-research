#!/usr/bin/env python3
"""Independent audit of zero-energy crossings in the spherical TI model.

This is an additive research check. It does not modify the original archive's
solver or validation suite. It compares (i) a reduced analytic j=1/2 equation,
(ii) the archive's exact secular determinant, and (iii) the archive's radial
finite-difference Hamiltonian with a banded eigensolver.

Run from the project root:
    python research_code/verify_zero_mode_crossings.py
"""
from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import eig_banded
from scipy.optimize import brentq, root

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import ti_exact as exact  # noqa: E402
import ti_sphere as sphere  # noqa: E402


def gapless_equation(c: float, u: float) -> float:
    """j=1/2 E=0 secular equation in the complex-root regime."""
    return (1.0 + c * c) * u * math.sin(2.0 * u) - 2.0 * (
        math.sinh(c * u) ** 2 + math.sin(u) ** 2
    )


def gapless_equation_du(c: float, u: float) -> float:
    return (1.0 + c * c) * (math.sin(2.0 * u) + 2.0 * u * math.cos(2.0 * u)) \
        - 2.0 * c * math.sinh(2.0 * c * u) - 2.0 * math.sin(2.0 * u)


def finite_difference_near_zero(R: float, n: int, M: float, A: float, B: float,
                                 j2: int = 1, parity: int = +1) -> float:
    """Return the signed eigenvalue nearest zero using the original radial matrix."""
    H, _ = sphere.sector_H(j2, parity, M, A, B, R, n)
    ab, _ = sphere._to_band(H)
    vals = eig_banded(ab, lower=True, select="v", select_range=(-0.35, 0.35),
                      eigvals_only=True)
    if len(vals) == 0:
        raise RuntimeError(f"No eigenvalue found near zero: R={R}, n={n}")
    return float(vals[np.argmin(np.abs(vals))])


def main() -> dict:
    A, B, M = 1.0, 1.0, 4.75
    q = 4.0 * B * M / (A * A)
    alpha = A / (2.0 * B)
    beta = math.sqrt(4.0 * B * M - A * A) / (2.0 * B)
    c = alpha / beta
    R0 = A / M

    u_roots = [
        brentq(lambda u: gapless_equation(c, u), 3.2, 3.6, xtol=1e-14),
        brentq(lambda u: gapless_equation(c, u), 4.0, 4.3, xtol=1e-14),
    ]
    exact_roots = [u / beta for u in u_roots]
    exact_ratios = [R / R0 for R in exact_roots]

    exact_det_checks = []
    for R in exact_roots:
        for parity in (+1, -1):
            exact_det_checks.append({
                "R": R,
                "parity": parity,
                "normalized_determinant": float(exact.F(0.0, 1, parity, M, A, B, R)),
            })

    fd_rows = []
    brackets = [(1.58, 1.61), (1.93, 1.97)]
    for n in (80, 120, 160, 200):
        roots_n = []
        for left, right in brackets:
            f_left = finite_difference_near_zero(left, n, M, A, B)
            f_right = finite_difference_near_zero(right, n, M, A, B)
            if f_left * f_right >= 0:
                raise RuntimeError(
                    f"Root not bracketed for n={n}: endpoints {f_left}, {f_right}"
                )
            r_n = brentq(lambda R: finite_difference_near_zero(R, n, M, A, B),
                         left, right, xtol=2e-8)
            roots_n.append(float(r_n))
        fd_rows.append({
            "n_radial_points": n,
            "R_roots": roots_n,
            "R_over_R0": [r / R0 for r in roots_n],
            "absolute_error_vs_exact": [abs(a - b) for a, b in zip(roots_n, exact_roots)],
        })

    tangency = root(
        lambda x: [gapless_equation(float(x[0]), float(x[1])),
                   gapless_equation_du(float(x[0]), float(x[1]))],
        x0=np.array([0.28, 3.73]), tol=1e-12,
    )
    if not tangency.success:
        raise RuntimeError("Tangency solve did not converge")
    c_star, u_star = map(float, tangency.x)
    q_star = 1.0 + 1.0 / (c_star * c_star)

    output = {
        "status": "reproduced; not a novelty claim",
        "dimensionless_parameters": {"A": A, "B": B, "M": M, "q_4BM_over_A2": q,
                                      "R0": R0, "alpha": alpha, "beta": beta, "c": c},
        "analytic_j_half_roots": {
            "u_betaR": u_roots,
            "R": exact_roots,
            "R_over_R0": exact_ratios,
        },
        "archived_exact_determinant_checks": exact_det_checks,
        "finite_difference_convergence": fd_rows,
        "first_lobe_tangency": {
            "c_star": c_star,
            "u_star": u_star,
            "q_star_4BM_over_A2": q_star,
            "material_ratio_abs_Delta_over_gamma_kDelta_star": q_star / 2.0,
            "scope": "Numerical tangency on pi < u < 3pi/2; global root-count theorem not established.",
        },
        "caveats": [
            "The two Bi2Te3-like zero crossings are already reported in Gioia et al. (2019).",
            "The analytic j=1/2 equation and first-lobe tangency are candidate extensions, not yet literature-cleared novelty.",
            "The equality case A^2=4BM is addressed separately using the confluent-basis Wronskian in docs/AUDIT_012.md; this script itself only checks q=19.",
        ],
    }
    out_path = ROOT / "research_data" / "zero_mode_crossing_audit.json"
    out_path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2))
    return output


if __name__ == "__main__":
    main()
