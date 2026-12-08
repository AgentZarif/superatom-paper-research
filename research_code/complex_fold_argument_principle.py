#!/usr/bin/env python3
"""Bounded complex-zero count for the higher-j fold equation.

For nu=l+1/2, folds on z=(1+i c)u satisfy
F_nu(z)=J_(nu+1)(z)-i J_nu(z)=0.
This compares multi-start SciPy root enumeration with a 50-digit
mpmath argument-principle winding count on a specified rectangle.

The result is a bounded-domain numerical audit, not a proof about the
whole first quadrant. Requires numpy, scipy, and mpmath.
"""
from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.optimize import root
from scipy.special import jv

ROOT = Path(__file__).resolve().parents[1]
XMAX, YMAX, EPS, N_EDGE = 45.0, 5.0, 1e-3, 3000


def enumerate_roots(l: int) -> list[dict[str, float]]:
    """Multi-start Newton enumeration inside the chosen rectangle."""
    nu = l + 0.5

    def residual(v: np.ndarray) -> np.ndarray:
        x, y = map(float, v)
        f = jv(nu + 1.0, x + 1j * y) - 1j * jv(nu, x + 1j * y)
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


def argument_principle_count(l: int) -> dict[str, float | int]:
    """Numerical winding number of F around the rectangle at 50 dps."""
    mp.mp.dps = 50
    nu = mp.mpf(l) + mp.mpf("0.5")
    xmax, ymax, eps = map(mp.mpf, (XMAX, YMAX, EPS))
    n = N_EDGE
    points: list[mp.mpc] = []
    for k in range(n):
        points.append(eps + (xmax - eps) * k / n + 1j * eps)
    for k in range(n):
        points.append(xmax + 1j * (eps + (ymax - eps) * k / n))
    for k in range(n):
        points.append((xmax - (xmax - eps) * k / n) + 1j * ymax)
    for k in range(n):
        points.append(eps + 1j * (ymax - (ymax - eps) * k / n))

    values = [mp.besselj(nu + 1, z) - 1j * mp.besselj(nu, z) for z in points]
    increments = [mp.arg(b / a) for a, b in zip(values, values[1:] + values[:1])]
    winding = mp.fsum(increments) / (2 * mp.pi)
    return {
        "winding": float(winding),
        "minimum_boundary_abs_F": float(min(abs(v) for v in values)),
        "maximum_abs_phase_increment": float(max(abs(v) for v in increments)),
        "decimal_precision": mp.mp.dps,
        "points_per_edge": N_EDGE,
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
            "counts_match": abs(contour["winding"] - len(roots)) < 1e-8,
            "roots": roots,
        })
    if not all(row["counts_match"] for row in rows):
        raise RuntimeError("Newton enumeration and contour winding counts disagree")
    result = {
        "status": "bounded-domain numerical zero-count audit; not a global first-fold proof",
        "function": "F_nu(z)=J_(nu+1)(z)-i J_nu(z), nu=l+1/2",
        "method": "multi-start SciPy Newton roots cross-checked by 50-digit mpmath argument-principle winding number",
        "rows": rows,
        "caveats": [
            "The argument principle counts zeros only inside the stated finite rectangle.",
            "A matching winding count validates the numerical enumeration in that rectangle, subject to contour evaluation accuracy.",
            "It does not exclude folds outside the rectangle or prove global threshold minimality in the whole first quadrant.",
        ],
    }
    out = ROOT / "research_data" / "complex_fold_argument_principle.json"
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps([
        {
            "j": r["j"], "newton_roots": r["newton_roots_found"],
            "winding": r["argument_principle"]["winding"],
            "minimum_boundary_abs_F": r["argument_principle"]["minimum_boundary_abs_F"],
            "max_phase_step": r["argument_principle"]["maximum_abs_phase_increment"],
            "first_q_fold": r["roots"][0]["q_fold"],
        }
        for r in rows
    ], indent=2))
    return result


if __name__ == "__main__":
    main()
