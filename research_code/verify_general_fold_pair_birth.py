#!/usr/bin/env python3
"""Verify the universal local pair-birth law at higher-j Bessel folds."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, root
from scipy.special import jv

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import ti_exact  # noqa: E402

# Deterministic starting points for the low-u fold branch, l=0,...,5.
SEEDS = [
    (0.27994987805304933, 3.7307446428271276),
    (0.17041207495565458, 5.077977400299746),
    (0.12385689948271142, 6.339997618672845),
    (0.09767676446777934, 7.557597961001292),
    (0.08079566643314832, 8.746614244477854),
    (0.06897039164761530, 9.915247452101248),
]
RELATIVE_Q_STEPS = (1e-4, 1e-6, 1e-8)


def ratio(l: int, z: complex) -> complex:
    return complex(jv(l + 1.5, z) / jv(l + 0.5, z))


def fold_system(l: int, x: np.ndarray) -> np.ndarray:
    c, u = map(float, x)
    if c <= 0.0 or u <= 0.0:
        return np.asarray([1e6 + abs(c), 1e6 + abs(u)])
    z = (1.0 + 1j * c) * u
    s = ratio(l, z)
    sp = 1.0 + s * s - (2 * l + 2) * s / z
    return np.asarray([s.real, ((1.0 + 1j * c) * sp).real])


def find_pair(l: int, c_star: float, u_star: float, q_star: float,
              relative_step: float) -> dict:
    dq = q_star * relative_step
    q = q_star + dq
    c = 1.0 / np.sqrt(q - 1.0)
    # Exact local prediction from the Taylor expansion at the fold.
    predicted_half_separation = float(np.sqrt(
        u_star * c_star**3 * dq / (2.0 * (1.0 + c_star**2))
    ))
    span = 4.0 * predicted_half_separation
    grid = np.linspace(u_star - span, u_star + span, 1001)
    vals = np.asarray([ratio(l, (1.0 + 1j * c) * u).real for u in grid])
    idx = np.flatnonzero(vals[:-1] * vals[1:] < 0.0)
    if len(idx) < 2:
        raise RuntimeError(
            f"l={l}, relative_step={relative_step}: did not bracket local pair"
        )
    roots_u = [float(brentq(
        lambda u: ratio(l, (1.0 + 1j * c) * u).real,
        grid[k], grid[k + 1], xtol=5e-15,
    )) for k in idx[:2]]
    measured_half_separation = 0.5 * (roots_u[1] - roots_u[0])
    measured_to_predicted = measured_half_separation / predicted_half_separation

    # Independent check against the archived exact determinant, both parities.
    beta = 0.5 * np.sqrt(q - 1.0)  # A=B=1
    M = q / 4.0
    det_residuals = []
    radii = []
    for u in roots_u:
        R = float(u / beta)
        radii.append(R)
        for parity in (+1, -1):
            det_residuals.append(float(
                ti_exact.F(0.0, 2 * l + 1, parity, M, 1.0, 1.0, R)
            ))

    return {
        "relative_q_step": relative_step,
        "q": float(q),
        "c": float(c),
        "u_roots": roots_u,
        "R_roots_A_equals_B_equals_1": radii,
        "predicted_half_separation": predicted_half_separation,
        "measured_half_separation": measured_half_separation,
        "measured_over_predicted": measured_to_predicted,
        "max_archived_determinant_residual_both_parities": max(det_residuals),
    }


def main() -> dict:
    rows = []
    for l, seed in enumerate(SEEDS):
        sol = root(lambda x: fold_system(l, x), np.asarray(seed), tol=1e-11)
        fold_res = float(np.linalg.norm(fold_system(l, sol.x)))
        if not sol.success or fold_res > 2e-9:
            raise RuntimeError(f"fold solve failed for l={l}: {sol.message}")
        c_star, u_star = map(float, sol.x)
        q_star = 1.0 + 1.0 / (c_star * c_star)
        pair_checks = [
            find_pair(l, c_star, u_star, q_star, step)
            for step in RELATIVE_Q_STEPS
        ]
        rows.append({
            "l": l, "j": l + 0.5,
            "c_star": c_star, "u_star": u_star, "q_star": q_star,
            "fold_system_residual": fold_res,
            "pair_birth_checks": pair_checks,
        })

    ratios = [
        check["measured_over_predicted"]
        for row in rows for check in row["pair_birth_checks"]
    ]
    residuals = [
        check["max_archived_determinant_residual_both_parities"]
        for row in rows for check in row["pair_birth_checks"]
    ]
    result = {
        "status": "numerical verification of an analytic local pair-birth law; not a global root-count proof",
        "fold_function": "g(c,u)=Re[J_(nu+1)((1+i c)u)/J_nu((1+i c)u)]",
        "fold_equation": "J_(nu+1)(z)=i J_nu(z), z=(1+i c)u, nu=l+1/2",
        "analytic_derivatives_at_fold": {
            "m": "2*nu+1=2*l+2",
            "g_u": 0,
            "g_c": "m/(1+c^2)>0",
            "g_uu": "2*m/u>0",
            "dc_dq": "-c^3/2",
            "half_separation": "sqrt[u_star*c_star^3*(q-q_star)/(2*(1+c_star^2))] + o(sqrt(q-q_star))",
        },
        "relative_q_steps": list(RELATIVE_Q_STEPS),
        "rows": rows,
        "summary": {
            "maximum_absolute_ratio_error": float(max(abs(x - 1.0) for x in ratios)),
            "maximum_archived_determinant_residual": float(max(residuals)),
        },
        "caveats": [
            "This validates the local pair-birth law at the selected low-u folds for l=0,...,5.",
            "It does not prove that these folds are globally the first thresholds for l>=1.",
            "The fold identity applies to every nonzero first-quadrant solution of the Bessel fold equation, but complete enumeration of those solutions remains open.",
        ],
    }
    out = ROOT / "research_data" / "general_fold_pair_birth.json"
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["summary"], indent=2))
    for row in rows:
        print(row["j"], [
            round(check["measured_over_predicted"], 10)
            for check in row["pair_birth_checks"]
        ])
    return result


if __name__ == "__main__":
    main()
