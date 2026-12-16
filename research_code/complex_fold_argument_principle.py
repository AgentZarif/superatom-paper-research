#!/usr/bin/env python3
"""Bounded numerical argument-principle audit for complex Bessel fold zeros.

For nu=l+1/2, the upper-half-plane fold equation is
J_(nu+1)(z)-i J_nu(z)=0. Multiplication by sqrt(pi/(2z)) is analytic and
nonzero in the rectangle, so the zeros equal those of
j_(l+1)(z)-i*j_l(z).

The script checks one finite rectangle only. Sampled contour winding is
numerical evidence, not an interval-certified proof.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.optimize import root
from scipy.special import spherical_jn

RECT = (0.001, 45.0, 0.001, 5.0)
SUBDIVISIONS = (250, 500, 1000, 2000, 4000)
MP_DPS = 80


def mpmath_spherical_pair(z: mp.mpc, l: int):
    """Return j_l(z), j_(l+1)(z), using the correct upward recurrence."""
    j0 = mp.sin(z) / z
    if l == 0:
        return j0, mp.sin(z) / z**2 - mp.cos(z) / z
    jm1 = j0
    j = mp.sin(z) / z**2 - mp.cos(z) / z  # j_1
    for n in range(1, l):
        jp = (2*n + 1) * j / z - jm1
        jm1, j = j, jp
    jp = (2*l + 1) * j / z - jm1
    return j, jp


def winding_count(l: int, n: int) -> dict:
    """80-digit sampled phase winding on the rectangle's boundary."""
    x0, x1, y0, y1 = map(mp.mpf, RECT)
    points = []
    # Counterclockwise orientation; vertices are not duplicated.
    for k in range(n):
        points.append(x0 + (x1-x0)*k/n + 1j*y0)
    for k in range(n):
        points.append(x1 + 1j*(y0 + (y1-y0)*k/n))
    for k in range(n):
        points.append((x1 - (x1-x0)*k/n) + 1j*y1)
    for k in range(n):
        points.append(x0 + 1j*(y1 - (y1-y0)*k/n))

    values = []
    for z in points:
        jl, jlp = mpmath_spherical_pair(z, l)
        values.append(jlp - 1j*jl)

    ratios = [values[(k+1) % len(values)] / values[k] for k in range(len(values))]
    increments = [mp.arg(value) for value in ratios]
    winding = mp.fsum(increments) / (2*mp.pi)
    return {
        "subdivisions_per_edge": n,
        "winding": float(winding),
        "minimum_boundary_abs_F": float(min(abs(value) for value in values)),
        "maximum_abs_phase_increment": float(max(abs(value) for value in increments)),
    }


def newton_roots(l: int) -> list[dict]:
    """Independent dense multi-start Newton enumeration, post-checked by residual."""
    x0, x1, y0, y1 = RECT

    def residual(v):
        z = float(v[0]) + 1j*float(v[1])
        value = spherical_jn(l+1, z) - 1j*spherical_jn(l, z)
        return np.asarray([value.real, value.imag])

    found = []
    for sx in np.arange(0.25, x1, 0.5):
        for sy in np.arange(0.05, y1, 0.2):
            sol = root(residual, [sx, sy], tol=1e-10)
            if not sol.success or np.linalg.norm(residual(sol.x)) > 1e-8:
                continue
            x, y = map(float, sol.x)
            if not (x0 < x < x1 and y0 < y < y1):
                continue
            if any(math.hypot(x-a, y-b) < 1e-5 for a, b in found):
                continue
            found.append((x, y))

    found.sort()
    return [
        {"x": x, "y": y, "q_fold": 1.0 + (x/y)**2}
        for x, y in found
    ]


def main() -> dict:
    mp.mp.dps = MP_DPS
    rows = []
    for l in range(4):
        contours = [winding_count(l, n) for n in SUBDIVISIONS]
        roots = newton_roots(l)
        winding_integers = [int(round(item["winding"])) for item in contours]
        row = {
            "l": l,
            "j": l + 0.5,
            "newton_roots_found": len(roots),
            "contour_counts": contours,
            "newton_roots": roots,
            "stable_winding": len(set(winding_integers)) == 1,
            "newton_matches_winding": len(roots) == winding_integers[-1],
            "phase_steps_below_pi_at_finest": (
                contours[-1]["maximum_abs_phase_increment"] < math.pi
            ),
            "minimum_q_fold_in_rectangle": min(r["q_fold"] for r in roots),
        }
        rows.append(row)

    result = {
        "status": "bounded-domain numerical argument-principle audit; not interval-certified",
        "function": (
            "F_l(z)=j_(l+1)(z)-i*j_l(z), equivalent to "
            "J_(nu+1)(z)-i*J_nu(z) up to a nonzero analytic factor, nu=l+1/2"
        ),
        "rectangle": {
            "real_min": RECT[0], "real_max": RECT[1],
            "imag_min": RECT[2], "imag_max": RECT[3],
        },
        "mpmath_decimal_precision": MP_DPS,
        "methods": (
            "80-digit sampled phase winding at five contour resolutions, "
            "with a corrected spherical-Bessel recurrence; independent dense "
            "multi-start SciPy Newton root search"
        ),
        "rows": rows,
        "caveats": [
            "The zero count applies only to the stated finite rectangle.",
            "Sampled phase winding is numerical and is not an interval-arithmetic certificate of the continuous boundary winding.",
            "Newton enumeration is a cross-check, not a completeness proof by itself.",
            "No claim is made about zeros outside the rectangle or global first-fold minimality over the entire first quadrant.",
        ],
    }
    output = Path(__file__).resolve().parents[1] / "research_data" / "complex_fold_argument_principle.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    summary = [{
        "j": row["j"],
        "newton_count": row["newton_roots_found"],
        "winding_by_resolution": [
            int(round(entry["winding"])) for entry in row["contour_counts"]
        ],
        "minimum_boundary_abs_F": row["contour_counts"][-1]["minimum_boundary_abs_F"],
        "maximum_phase_step": row["contour_counts"][-1]["maximum_abs_phase_increment"],
        "minimum_q_fold_in_rectangle": row["minimum_q_fold_in_rectangle"],
    } for row in rows]
    print(json.dumps(summary, indent=2))

    if not all(
        row["stable_winding"] and row["newton_matches_winding"]
        and row["phase_steps_below_pi_at_finest"]
        for row in rows
    ):
        raise RuntimeError("Contour count and Newton enumeration did not consistently agree")
    return result


if __name__ == "__main__":
    main()
