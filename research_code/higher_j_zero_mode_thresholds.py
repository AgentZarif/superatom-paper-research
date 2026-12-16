#!/usr/bin/env python3
"""Reproducible higher-angular-momentum zero-mode fold audit.

Model: H=(M-B k^2) tau_z + A tau_x (sigma.k), hard-wall sphere.
Numerical validation uses A=B=1, q=4BM/A^2, and M=q/4.

This computes the low-u fold branch in each j=l+1/2 sector, checks the
two roots just above each fold against the archived exact determinant,
and probes the large-l relations recorded in the research status.

Numerical results do not prove global root-count completeness for l>=1
or a uniform asymptotic remainder bound.

Run from the project root:
    python research_code/higher_j_zero_mode_thresholds.py
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, root
from scipy.special import jv

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import ti_exact  # noqa: E402

AIRY_ALPHA = 1.85575708148923847841656312059


def bessel_ratio(l: int, z: complex) -> complex:
    den = jv(l + 0.5, z)
    if abs(den) < 1e-280:
        raise FloatingPointError("Bessel-ratio denominator is numerically singular")
    return complex(jv(l + 1.5, z) / den)


def fold_residual(l: int, x: np.ndarray) -> np.ndarray:
    c, u = map(float, x)
    if not (c > 0.0 and u > 0.0):
        return np.array([1e6 + abs(c), 1e6 + abs(u)])
    z = (1.0 + 1j * c) * u
    s = bessel_ratio(l, z)
    sp = 1.0 + s * s - (2 * l + 2) * s / z
    return np.array([s.real, ((1.0 + 1j * c) * sp).real])


def solve_first_fold(l: int) -> dict[str, float]:
    if l == 0:
        x0 = np.array([0.27994987805305, 3.73074464282713])
    elif l == 1:
        x0 = np.array([0.17041207495565, 5.07797740029975])
    else:
        nu = l + 0.5
        x0 = np.array([0.5 / nu, nu + AIRY_ALPHA * nu ** (1.0 / 3.0) + 1.0])
    sol = root(lambda x: fold_residual(l, x), x0, tol=1e-11)
    residual = float(np.linalg.norm(fold_residual(l, sol.x)))
    if residual > 2e-9 or sol.x[0] <= 0 or sol.x[1] <= 0:
        raise RuntimeError(f"fold solve failed for l={l}: {sol.message}; residual={residual}")
    c, u = map(float, sol.x)
    q = 1.0 + 1.0 / (c * c)
    z = (1.0 + 1j * c) * u
    s = bessel_ratio(l, z)
    sp = 1.0 + s * s - (2 * l + 2) * s / z
    spp = 2.0 * s * sp - (2 * l + 2) * (sp / z - s / (z * z))
    curvature = float(((1.0 + 1j * c) ** 2 * spp).real)
    return {
        "l": int(l), "j": float(l + 0.5), "nu": float(l + 0.5),
        "c_star": c, "u_star": u, "q_star": q,
        "q_over_nu2": q / (l + 0.5) ** 2,
        "c_nu": c * (l + 0.5),
        "fold_ratio_real": float(s.real),
        "fold_ratio_imag": float(s.imag),
        "fold_equation_residual": residual,
        "second_derivative": curvature,
        "fold_is_local_minimum": bool(curvature > 0.0),
    }


def roots_just_above_fold(l: int, fold: dict[str, float], relative_step: float = 0.02):
    q = fold["q_star"] * (1.0 + relative_step)
    c = 1.0 / math.sqrt(q - 1.0)
    u_star = fold["u_star"]
    span = max(0.5, 0.25 * u_star)
    grid = np.linspace(max(1e-7, u_star - span), u_star + span, 12001)
    vals = np.asarray([bessel_ratio(l, (1.0 + 1j * c) * u).real for u in grid])
    idx = np.flatnonzero(vals[:-1] * vals[1:] < 0.0)
    if len(idx) < 2:
        raise RuntimeError(f"did not bracket the local root pair for l={l}")
    u_roots = [float(brentq(
        lambda u: bessel_ratio(l, (1.0 + 1j * c) * u).real,
        grid[k], grid[k + 1], xtol=1e-13,
    )) for k in idx[:2]]
    beta = 0.5 * math.sqrt(q - 1.0)  # A=B=1
    radii = [u / beta for u in u_roots]
    M = q / 4.0
    checks = []
    for u, radius in zip(u_roots, radii):
        for parity in (+1, -1):
            value = float(ti_exact.F(0.0, 2 * l + 1, parity, M, 1.0, 1.0, radius))
            checks.append({"u": u, "R": radius, "parity": parity, "F": value})
    return {
        "q": q, "c": c, "u_roots": u_roots, "R_roots": radii,
        "determinant_checks": checks,
        "max_normalized_determinant": max(row["F"] for row in checks),
    }


def first_bessel_zero(nu: float) -> float:
    center = nu + AIRY_ALPHA * nu ** (1.0 / 3.0)
    left, right = center - 1.0, center + 1.0
    fl, fr = float(jv(nu, left)), float(jv(nu, right))
    if fl * fr >= 0.0:
        raise RuntimeError(f"failed to bracket first J_{nu} zero")
    return float(brentq(lambda x: jv(nu, x), left, right, xtol=1e-12))


def high_l_asymptotic_row(l: int) -> dict[str, float]:
    fold = solve_first_fold(l)
    nu = fold["nu"]
    u, c = fold["u_star"], fold["c_star"]
    a = c * u
    jnu = first_bessel_zero(nu)
    jnu1 = first_bessel_zero(nu + 1.0)
    mean_shift = u - 0.5 * (jnu + jnu1)
    imag_shift = a - 0.5 * (jnu1 - jnu)
    pred_mean = -1.0 / (8.0 * nu)
    pred_imag = AIRY_ALPHA / (6.0 * nu ** (2.0 / 3.0))
    return {
        "l": l, "nu": nu, "c_nu": fold["c_nu"],
        "q_over_nu2": fold["q_over_nu2"],
        "u": u, "a": a, "j_nu_1": jnu, "j_nu_plus_1_1": jnu1,
        "u_minus_mean_zero": mean_shift, "predicted_u_shift": pred_mean,
        "a_minus_half_gap": imag_shift, "predicted_imag_shift": pred_imag,
        "mean_shift_error": mean_shift - pred_mean,
        "imag_shift_error": imag_shift - pred_imag,
    }


def scan_q19(l_max: int = 10, u_max: float = 80.0):
    q = 19.0
    c = 1.0 / math.sqrt(q - 1.0)
    us = np.linspace(0.05, u_max, 30001)
    out = []
    for l in range(l_max + 1):
        vals = np.asarray([bessel_ratio(l, (1.0 + 1j * c) * u).real for u in us])
        idx = np.flatnonzero(vals[:-1] * vals[1:] < 0.0)
        roots_u = [float(brentq(
            lambda u: bessel_ratio(l, (1.0 + 1j * c) * u).real,
            us[k], us[k + 1], xtol=1e-12,
        )) for k in idx]
        out.append({
            "l": l, "j": l + 0.5, "q": q, "u_scan_max": u_max,
            "sign_change_root_count": len(roots_u), "u_roots": roots_u,
        })
    return out


def main() -> dict:
    folds = [solve_first_fold(l) for l in range(11)]
    validations = [roots_just_above_fold(l, folds[l]) for l in range(11)]
    high_l = [high_l_asymptotic_row(l) for l in (20, 50, 100, 200, 500)]
    q19 = scan_q19()
    result = {
        "status": "numerical higher-sector extension; no global completeness or novelty claim",
        "model": "H=(M-B k^2) tau_z + A tau_x (sigma.k), hard-wall sphere",
        "dimensionless_mapping": (
            "A=B=1, M=q/4, q=4BM/A^2; c=1/sqrt(q-1), "
            "u=sqrt(q-1) R/2"
        ),
        "derived_zero_mode_condition": "Re[J_(nu+1)(z)/J_nu(z)]=0, z=(1+i c)u, nu=l+1/2",
        "fold_condition": "J_(nu+1)(z)=i J_nu(z) on the first-quadrant low-u fold branch",
        "riccati_identity": "S'=1+S^2-(2l+2)S/z for S=J_(nu+1)/J_nu",
        "first_fold_thresholds_l_0_to_10": folds,
        "determinant_cross_checks_at_q_1p02_qstar": validations,
        "q19_finite_scan": q19,
        "high_l_asymptotic_probe": {
            "alpha": AIRY_ALPHA,
            "claimed_relations_tested": [
                "c_nu -> 1/2", "q_star/nu^2 -> 4",
                "u-(j_(nu,1)+j_(nu+1,1))/2 ~ -1/(8nu)",
                "c*u-(j_(nu+1,1)-j_(nu,1))/2 ~ alpha/(6nu^(2/3))",
            ],
            "rows": high_l,
        },
        "scope_and_caveats": [
            "Fold solves are numerical; the selected branch is the low-u branch found from deterministic seeds.",
            "For l>=1, global first-threshold status over all radial branches is not proved.",
            "The q=19 scan is finite in u and only detects sign changes; it is not a completeness theorem.",
            "Gioia et al. (2019) already report the spherical hard-wall spectrum and Bi2Te3-like two-radius j=1/2 gap closure.",
            "Olver (1954) and DLMF cover extensive complex Bessel/Hankel zero and asymptotic literature.",
            "Novelty and a physical consequence beyond the known hard-wall spectrum remain unresolved.",
        ],
    }
    out_json = ROOT / "research_data" / "higher_j_zero_mode_thresholds.json"
    out_csv = ROOT / "research_data" / "higher_j_zero_mode_thresholds.csv"
    out_json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        fields = [
            "l", "j", "nu", "c_star", "u_star", "q_star",
            "q_over_nu2", "second_derivative", "fold_equation_residual",
        ]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in folds:
            writer.writerow({key: row[key] for key in fields})
    print(json.dumps({
        "folds": folds,
        "high_l": high_l,
        "max_normalized_determinant": max(
            v["max_normalized_determinant"] for v in validations
        ),
        "q19_root_counts": [
            {"j": r["j"], "count": r["sign_change_root_count"]} for r in q19
        ],
    }, indent=2))
    return result


if __name__ == "__main__":
    main()
