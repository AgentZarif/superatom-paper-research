#!/usr/bin/env python3
"""Extend the interval global-first-fold audit through j=7/2.

This reuses the interval contour and Krawczyk primitives in
verify_global_first_fold_low_sectors.py, but moves the inner radius from 0.1
to 0.5. The small origin disk is excluded using the regularized spherical-
Bessel series j_l(z)=z^l S_l(z)/(2l+1)!! and the bound
|j_(l+1)/j_l|<1 for |z|<=sqrt(2)/2. This reduces the contour subdivision
burden sufficiently to include l=3.

Run from the project root:
    python research_code/verify_global_first_fold_l0_to_l3.py
Requires mpmath.
"""
from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path
import mpmath as mp

import verify_global_first_fold_low_sectors as core

core.mp.iv.dps = 50
core.mp.mp.dps = 60
core.EPS = Fraction(1, 2)
core.CERTIFIED_RADII = {
    0: Fraction(51, 10),
    1: Fraction(111, 10),
    2: Fraction(14, 1),
    3: Fraction(18, 1),
}
core.ROOTS[3] = [
    (7.557597961001295, 0.738201715978886, 105.813559393677),
    (11.036470485187516, 0.898685345529529, 151.815192437733),
    (14.346659252034348, 1.016155428499916, 200.333955039794),
    (17.592124319931344, 1.110210131930039, 252.088139088306),
]


def series_L(l: int, z, N: int = 30):
    """Interval Taylor enclosure of L=K/z^(2l+3) for |z|=1/2."""
    S = mp.iv.mpc(0, 0)
    T = mp.iv.mpc(0, 0)
    for k in range(N + 1):
        s_k = mp.iv.mpf(1) / (
            2**k * core.math.factorial(k)
            * core.double_factorial(2 * l + 2 * k + 1)
        )
        t_k = mp.iv.mpf(1) / (
            2**k * core.math.factorial(k)
            * core.double_factorial(2 * l + 2 * k + 3)
        )
        S += (-1) ** k * s_k * z ** (2 * k)
        T += (-1) ** k * t_k * z ** (2 * k + 1)
    G = T - 1j * S
    value = 2 * (1j) ** (-(l + 2)) * mp.iv.exp(1j * z) * G

    radius = mp.mpf("0.5")
    k = N + 1
    s0 = mp.mpf(1) / (
        2**k * core.math.factorial(k)
        * core.double_factorial(2 * l + 2 * k + 1)
    )
    t0 = mp.mpf(1) / (
        2**k * core.math.factorial(k)
        * core.double_factorial(2 * l + 2 * k + 3)
    )
    ratio = radius**2 / (2 * (k + 1) * (2 * l + 2 * k + 3))
    tail = (s0 * radius ** (2 * k) + t0 * radius ** (2 * k + 1)) / (1 - ratio)
    tail = 2 * mp.e**radius * tail * (1 + mp.mpf("1e-45"))
    tail_iv = mp.iv.mpf(str(tail))
    tail_iv = mp.iv.mpf([-tail_iv.b, tail_iv.b])
    return mp.iv.mpc(value.real + tail_iv, value.imag + tail_iv)


def small_disk_ratio_bound(l: int) -> dict:
    """Use S_l series bounds to prove |j_(l+1)/j_l|<1 in |z|<=sqrt(2)/2."""
    radius = mp.sqrt(2) / 2
    delta_l = mp.e ** (radius**2 / (2 * (2 * l + 3))) - 1
    delta_next = mp.e ** (radius**2 / (2 * (2 * l + 5))) - 1
    ratio_bound = radius / (2 * l + 3) * (1 + delta_next) / (1 - delta_l)
    ratio_bound *= 1 + mp.mpf("1e-40")
    return {
        "quarter_disk_radius": float(radius),
        "relative_S_l_deviation_bound": float(delta_l),
        "relative_S_lplus1_deviation_bound": float(delta_next),
        "absolute_j_next_over_j_bound": float(ratio_bound),
        "strictly_below_one": bool(ratio_bound < 1),
    }


core.series_L = series_L
core.small_disk_L_bound = small_disk_ratio_bound


def main() -> dict:
    rows = []
    for l, radius in core.CERTIFIED_RADII.items():
        row = core.certify_sector(l, radius)
        row["roots_found_by_newton"] = [
            {"x": x, "y": y, "q_fold": q} for x, y, q in core.ROOTS[l]
        ]
        row["krawczyk_root_isolations"] = [
            core.interval_root_isolation(l, (x, y)) for x, y, _ in core.ROOTS[l]
        ]
        row["root_count_matches_newton"] = (
            row["unique_integer_winding"] == len(core.ROOTS[l])
        )
        row["all_root_boxes_isolated"] = all(
            item["krawczyk_strictly_inside_box"]
            for item in row["krawczyk_root_isolations"]
        )
        q_boxes = [
            [mp.mpf(item["q_fold_interval"][0]), mp.mpf(item["q_fold_interval"][1])]
            for item in row["krawczyk_root_isolations"]
        ]
        row["first_fold_q_interval_is_strictly_below_next"] = (
            len(q_boxes) == 1 or q_boxes[0][1] < min(q[0] for q in q_boxes[1:])
        )
        rows.append(row)

    result = {
        "status": "interval-enclosed global first-fold count for l=0,1,2,3",
        "fold_function": "F_l(z)=j_(l+1)(z)-i*j_l(z); q_fold=1+(Re(z)/Im(z))^2",
        "quarter_annulus_inner_radius": 0.5,
        "quarter_disk_radii": {
            str(l): float(core.frac_mp(r))
            for l, r in core.CERTIFIED_RADII.items()
        },
        "small_disk_exclusion": (
            "j_l=z^l*S_l/(2l+1)!!; |S_l-1|<=exp(r^2/[2(2l+3)])-1; "
            "|j_(l+1)/j_l|<1 for |z|<=sqrt(2)/2, so F_l cannot vanish there."
        ),
        "interval_contour_test": (
            "Adaptive mpmath.iv bounds of K and K' per contour cell; the cell image "
            "lies in a zero-free disk if sup|K'|*half_length < 0.95*lower|K(mid)|."
        ),
        "tail_bounds": core.TAIL_DATA,
        "sectors": rows,
        "scope": [
            "The interval winding count and Krawczyk root isolation agree for all four sectors.",
            "Combined with the analytic tail bounds, the smallest q_fold is globally minimal for j=1/2,3/2,5/2,7/2.",
            "No claim is made for j>=9/2, other boundary conditions, lattice models, or material-specific predictions."
        ],
    }
    output = Path(__file__).resolve().parents[1] / "research_data" / "global_first_fold_l0_to_l3.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps([
        {
            "j": row["j"],
            "count": row["unique_integer_winding"],
            "cells": row["adaptive_outer_contour_cells"],
            "q_first": row["krawczyk_root_isolations"][0]["q_fold_interval"],
            "small_disk_ratio": row["small_origin_disk"]["absolute_j_next_over_j_bound"],
        }
        for row in rows
    ], indent=2))
    if not all(
        row["interval_contains_unique_integer"]
        and row["root_count_matches_newton"]
        and row["all_root_boxes_isolated"]
        and row["first_fold_q_interval_is_strictly_below_next"]
        and row["small_origin_disk"]["strictly_below_one"]
        for row in rows
    ):
        raise RuntimeError("One or more interval proof checks failed")
    return result


if __name__ == "__main__":
    main()
