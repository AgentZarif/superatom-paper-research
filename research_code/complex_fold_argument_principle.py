#!/usr/bin/env python3
"""Bounded complex-zero count for the higher-j fold equation.

For nu=l+1/2, folds on the upper-half-plane ray z=(1+i c)u satisfy
F_nu(z)=J_(nu+1)(z)-i J_nu(z)=0.
This script compares multi-seed SciPy root enumeration with two independent
50-digit numerical argument-principle calculations (sampled phase winding and
a logarithmic-derivative contour integral) on one specified rectangle. The
result is a bounded-domain numerical audit, not a formal proof or a result
about the whole first quadrant.

Run from the project root:
    python research_code/complex_fold_argument_principle.py
Requires numpy, scipy, and mpmath.
"""
from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.optimize import root
from scipy.special import jv

ROOT = Path(__file__).resolve().parents[1]
XMAX = 45.0
YMAX = 5.0
EPS = 1e-3
N_EDGE = 3000


def enumerate_roots(l: int) -> list[dict[str, float]]:
    """Multi-start Newton enumeration inside the chosen rectangle."""
    nu = l + 0.5

    def residual(v: np.ndarray) -> np.ndarray:
        x, y = map(float, v)
        z = x + 1j * y
        f = jv(nu + 1.0, z) - 1j * jv(nu, z)
        return np.array([f.real, f.imag])

    found: list[tuple[float, float, float]] = []
    for x0 in np.arange(0.25, XMAX, 0.75):
        for y0 in np.arange(0.05, YMAX, 0.15):
            sol = root(residual, np.array([x0, y0]), tol=1e-10)
            if not sol.success or np.linalg.norm(residual(sol.x)) >= 1e-8:
                continue
            x, y = map(float, sol.x)
            if not (EPS < x < XMAX and EPS < y < YMAX):
                continue
            if any(np.hypot(x - a, y - b) < 1e-5 for a, b, _ in found):
                continue
            found.append((x, y, float(np.linalg.norm(residual(sol.x)))))

    found.sort(key=lambda item: item[0])
    return [
        {"x": x, "y": y, "c": y / x,
         "q_fold": 1.0 + (x / y) ** 2, "residual": res}
        for x, y, res in found
    ]


def argument_principle_count(l: int) -> dict:
    """Cross-check sampled phase winding and high-precision log-derivative integral."""
    nu_float = l + 0.5
    n = N_EDGE
    points = np.concatenate([
        np.linspace(EPS + 1j * EPS, XMAX + 1j * EPS, n, endpoint=False),
        XMAX + 1j * np.linspace(EPS, YMAX, n, endpoint=False),
        np.linspace(XMAX + 1j * YMAX, EPS + 1j * YMAX, n, endpoint=False),
        EPS + 1j * np.linspace(YMAX, EPS, n, endpoint=False),
    ])
    values_np = jv(nu_float + 1.0, points) - 1j * jv(nu_float, points)
    increments_np = np.angle(np.roll(values_np, -1) / values_np)
    winding = float(np.sum(increments_np) / (2.0 * np.pi))
    minimum_boundary = float(np.min(np.abs(values_np)))
    maximum_phase_increment = float(np.max(np.abs(increments_np)))

    # Evaluate (2 pi i)^(-1) integral F'(z)/F(z) dz using mpmath
    # at 50 dps. This is independent of the sampled phase-increment sum.
    mp.mp.dps = 50
    nu = mp.mpf(l) + mp.mpf("0.5")
    xmax, ymax, eps = map(mp.mpf, (XMAX, YMAX, EPS))

    def f_and_df(z: mp.mpc) -> tuple[mp.mpc, mp.mpc]:
        j0 = mp.besselj(nu, z)
        j1 = mp.besselj(nu + 1, z)
        j2 = mp.besselj(nu + 2, z)
        f = j1 - 1j * j0
        df = (nu + 1) * j1 / z - j2 - 1j * (nu * j0 / z - j1)
        return f, df

    def logarithmic_derivative(z: mp.mpc, dz: mp.mpc) -> mp.mpc:
        f, df = f_and_df(z)
        return df / f * dz / (2 * mp.pi * 1j)

    contour_segments = [
        lambda t: logarithmic_derivative(eps + (xmax - eps) * t + 1j * eps, xmax - eps),
        lambda t: logarithmic_derivative(xmax + 1j * (eps + (ymax - eps) * t), 1j * (ymax - eps)),
        lambda t: logarithmic_derivative(xmax - (xmax - eps) * t + 1j * ymax, -(xmax - eps)),
        lambda t: logarithmic_derivative(eps + 1j * (ymax - (ymax - eps) * t), -1j * (ymax - eps)),
    ]
    integral_pieces = [mp.quad(segment, [0, 1]) for segment in contour_segments]
    integral_count = mp.fsum(integral_pieces)

    return {
        "phase_winding": winding,
        "log_derivative_integral": {
            "real": float(mp.re(integral_count)),
            "imag": float(mp.im(integral_count)),
        },
        "minimum_boundary_abs_F_scipy": minimum_boundary,
        "maximum_abs_phase_increment_scipy": maximum_phase_increment,
        "decimal_precision_integral": mp.mp.dps,
        "points_per_edge_phase": n,
    }


def main() -> dict:
    rows = []
    for l in range(4):
        roots = enumerate_roots(l)
        contour = argument_principle_count(l)
        rows.append({
            "l": l,
            "j": l + 0.5,
            "rectangle": {
                "real_min": EPS, "real_max": XMAX,
                "imag_min": EPS, "imag_max": YMAX,
            },
            "newton_roots_found": len(roots),
            "argument_principle": contour,
            "counts_match": (
                abs(contour["phase_winding"] - len(roots)) < 1e-8
                and abs(contour["log_derivative_integral"]["real"] - len(roots)) < 1e-7
                and abs(contour["log_derivative_integral"]["imag"]) < 1e-7
            ),
            "roots": roots,
        })
    if not all(row["counts_match"] for row in rows):
        raise RuntimeError("Newton enumeration and contour calculations disagree")
    result = {
        "status": "bounded-domain numerical zero-count audit; not a global first-fold proof",
        "function": "F_nu(z)=J_(nu+1)(z)-i J_nu(z), nu=l+1/2",
        "method": "multi-start SciPy Newton roots cross-checked by SciPy phase sampling and a 50-digit mpmath logarithmic-derivative contour integral",
        "rows": rows,
        "caveats": [
            "Both contour calculations concern only the stated finite rectangle.",
            "Phase sampling and adaptive logarithmic-derivative quadrature are numerical approximations, not interval-certified enclosures.",
            "Agreement with multi-start Newton is strong bounded-domain numerical evidence, but not a formal zero-count certificate.",
            "It does not exclude folds outside the rectangle or prove global threshold minimality in the whole first quadrant.",
        ],
    }
    out = ROOT / "research_data" / "complex_fold_argument_principle.json"
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps([
        {
            "j": r["j"], "newton_roots": r["newton_roots_found"],
            "phase_winding": r["argument_principle"]["phase_winding"],
            "log_derivative_integral": r["argument_principle"]["log_derivative_integral"]["real"],
            "log_integral_imaginary_residual": r["argument_principle"]["log_derivative_integral"]["imag"],
            "minimum_boundary_abs_F_scipy": r["argument_principle"]["minimum_boundary_abs_F_scipy"],
            "max_phase_step_scipy": r["argument_principle"]["maximum_abs_phase_increment_scipy"],
            "first_q_fold": min(root["q_fold"] for root in r["roots"]),
        }
        for r in rows
    ], indent=2))
    return result


if __name__ == "__main__":
    main()
