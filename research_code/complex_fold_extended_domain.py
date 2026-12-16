#!/usr/bin/env python3
"""Extended bounded-domain count of complex spherical-Bessel fold zeros.

F_l(z)=j_(l+1)(z)-i*j_l(z), equivalent to J_(nu+1)-i J_nu up to a
nonzero analytic factor, nu=l+1/2. Combines 70-digit sampled phase winding
at multiple resolutions with dense multi-start Newton roots. This is a
finite-domain numerical audit, not interval certification.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.optimize import root
from scipy.special import spherical_jn

X_MIN, X_MAX, Y_MIN, Y_MAX = 0.001, 100.0, 0.001, 10.0
SUBDIVISIONS = (750, 1500, 3000)
MP_DPS = 70


def spherical_pair_mp(z: mp.mpc, l: int):
    j0 = mp.sin(z) / z
    if l == 0:
        return j0, mp.sin(z) / z**2 - mp.cos(z) / z
    jm1 = j0
    j = mp.sin(z) / z**2 - mp.cos(z) / z
    for n in range(1, l):
        jp = (2*n + 1) * j / z - jm1
        jm1, j = j, jp
    jp = (2*l + 1) * j / z - jm1
    return j, jp


def winding(l: int, n: int) -> dict:
    x0, x1, y0, y1 = map(mp.mpf, (X_MIN, X_MAX, Y_MIN, Y_MAX))
    points = []
    for k in range(n):
        points.append(x0 + (x1-x0)*k/n + 1j*y0)
    for k in range(n):
        points.append(x1 + 1j*(y0 + (y1-y0)*k/n))
    for k in range(n):
        points.append(x1 - (x1-x0)*k/n + 1j*y1)
    for k in range(n):
        points.append(x0 + 1j*(y1 - (y1-y0)*k/n))
    values = []
    for z in points:
        jl, jlp = spherical_pair_mp(z, l)
        values.append(jlp - 1j*jl)
    increments = [
        mp.arg(values[(k+1) % len(values)] / values[k])
        for k in range(len(values))
    ]
    return {
        "subdivisions_per_edge": n,
        "winding": float(mp.fsum(increments) / (2*mp.pi)),
        "minimum_boundary_abs_F": float(min(abs(v) for v in values)),
        "maximum_abs_phase_increment": float(max(abs(a) for a in increments)),
    }


def newton_roots(l: int) -> list[dict]:
    def residual(v):
        z = float(v[0]) + 1j*float(v[1])
        value = spherical_jn(l+1, z) - 1j*spherical_jn(l, z)
        return np.asarray([value.real, value.imag])

    found: list[tuple[float, float]] = []
    for x0 in np.arange(0.25, X_MAX, 0.8):
        for y0 in np.arange(0.05, Y_MAX, 0.3):
            solution = root(residual, [x0, y0], tol=1e-10)
            if not solution.success or np.linalg.norm(residual(solution.x)) > 1e-8:
                continue
            x, y = map(float, solution.x)
            if not (X_MIN < x < X_MAX and Y_MIN < y < Y_MAX):
                continue
            if any(math.hypot(x-a, y-b) < 1e-5 for a, b in found):
                continue
            found.append((x, y))
    found.sort()
    return [{"x": x, "y": y, "q_fold": 1.0 + (x/y)**2} for x, y in found]


def main() -> dict:
    mp.mp.dps = MP_DPS
    rows = []
    for l in range(4):
        contours = [winding(l, n) for n in SUBDIVISIONS]
        roots = newton_roots(l)
        windings = [int(round(item["winding"])) for item in contours]
        row = {
            "l": l,
            "j": l + 0.5,
            "newton_root_count": len(roots),
            "contour_results": contours,
            "winding_stable": len(set(windings)) == 1,
            "newton_matches_finest_winding": len(roots) == windings[-1],
            "phase_steps_below_pi": all(
                x["maximum_abs_phase_increment"] < math.pi for x in contours
            ),
            "minimum_q_fold_in_rectangle": min(x["q_fold"] for x in roots),
            "first_five_q_fold": [x["q_fold"] for x in roots[:5]],
            "last_q_fold_in_rectangle": roots[-1]["q_fold"],
            "roots": roots,
        }
        rows.append(row)

    result = {
        "status": "extended bounded-domain numerical count; not interval-certified",
        "function": "j_(l+1)(z)-i*j_l(z), equivalent to J_(nu+1)-iJ_nu, nu=l+1/2",
        "rectangle": {
            "real_min": X_MIN, "real_max": X_MAX,
            "imag_min": Y_MIN, "imag_max": Y_MAX,
        },
        "mpmath_decimal_precision": MP_DPS,
        "subdivisions_per_edge": list(SUBDIVISIONS),
        "methods": "high-precision sampled phase winding plus dense multi-start SciPy Newton enumeration",
        "rows": rows,
        "caveats": [
            "The count concerns only the stated finite rectangle.",
            "Sampled phase winding is not a formal interval-arithmetic certificate.",
            "Newton enumeration is an independent numerical cross-check, not a proof by itself.",
            "No global first-fold theorem for the entire first quadrant follows.",
        ],
    }
    output = Path(__file__).resolve().parents[1] / "research_data" / "complex_fold_extended_domain.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps([{
        "j": r["j"],
        "newton_count": r["newton_root_count"],
        "winding_by_resolution": [int(round(x["winding"])) for x in r["contour_results"]],
        "min_boundary_abs_F": r["contour_results"][-1]["minimum_boundary_abs_F"],
        "max_phase_step": r["contour_results"][-1]["maximum_abs_phase_increment"],
        "q_first": r["minimum_q_fold_in_rectangle"],
        "q_last": r["last_q_fold_in_rectangle"],
    } for r in rows], indent=2))
    if not all(
        r["winding_stable"] and r["newton_matches_finest_winding"]
        and r["phase_steps_below_pi"]
        for r in rows
    ):
        raise RuntimeError("Extended contour winding and Newton enumeration did not agree")
    return result


if __name__ == "__main__":
    main()
