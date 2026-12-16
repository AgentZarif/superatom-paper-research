#!/usr/bin/env python3
"""Interval-enclosed argument-principle audit for the first three j sectors.

The fold equation is F_l(z)=j_(l+1)(z)-i*j_l(z)=0, with z=x+i y in the
first quadrant. An explicit polynomial-exponential representation gives
an entire auxiliary function K_l with the same nonzero zeros. Adaptive
interval derivative bounds certify the outer contour; a Taylor majorant
handles the small quarter-disk at the origin. Krawczyk inclusions isolate
each counted root.

Run from the repository root:
    python research_code/verify_global_first_fold_low_sectors.py
Requires mpmath.
"""
from __future__ import annotations

from fractions import Fraction
import json
import math
from pathlib import Path
import time

import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
mp.iv.dps = 50
mp.mp.dps = 60
EPS = Fraction(1, 10)
ETA = 0.95
CERTIFIED_RADII = {0: Fraction(51, 10), 1: Fraction(111, 10), 2: Fraction(14, 1)}
TAIL_DATA = {
    0: {"Q": 13.759670, "r0": 1.0, "K": 1.0 / 3.0,
        "y_plus": 1.357601304754964, "radius_bound": 5.035890239862468},
    1: {"Q": 35.434936, "r0": 3.0, "K": 3.0 / 11.0,
        "y_plus": 1.848847204745537, "radius_bound": 11.00567914371307},
    2: {"Q": 66.186790, "r0": 10.0, "K": 15.0 / 31.0,
        "y_plus": 1.666430760880165, "radius_bound": 13.55729146887403},
    3: {"Q": 105.813560, "r0": 18.0, "K": 20.0 / 31.0,
        "y_plus": 1.628322221112435, "radius_bound": 16.74985348876995},
}
ROOTS = {
    0: [(3.730744642827128, 1.044421507806522, 13.7596697711761)],
    1: [
        (5.077977400299745, 0.865348665362998, 35.4349352748918),
        (8.368637425564534, 1.088890965858670, 60.0664289939181),
    ],
    2: [
        (6.339997618672834, 0.785252447776576, 66.1867894391545),
        (9.725269482336094, 0.970973435983426, 101.3202466650824),
        (12.983207414908128, 1.103167650276855, 139.509944321445),
    ],
}


def frac_iv(value: Fraction):
    return mp.iv.mpf(value.numerator) / mp.iv.mpf(value.denominator)


def frac_mp(value: Fraction):
    return mp.mpf(value.numerator) / mp.mpf(value.denominator)


def double_factorial(n: int) -> int:
    value = 1
    for x in range(n, 0, -2):
        value *= x
    return value


def polynomial_coefficients(l: int):
    """Return P,Q with K_l(z)=Q_l(z)+(-1)^l exp(2iz)P_l(z)."""
    from math import factorial

    def a(n: int, m: int) -> int:
        return factorial(n + m) // (
            factorial(m) * factorial(n - m) * 2**m
        )

    A = [
        (1j) ** m * (a(l + 1, m) + (a(l, m) if m <= l else 0))
        for m in range(l + 2)
    ]
    B = [
        (-1j) ** m * (a(l + 1, m) - (a(l, m) if m <= l else 0))
        for m in range(l + 2)
    ]
    P = [0j] * (l + 3)
    Q = [0j] * (l + 3)
    for m, value in enumerate(A):
        P[l + 2 - m] = value
    for m, value in enumerate(B):
        Q[l + 2 - m] = value
    return (
        [int(v.real) + 1j * int(v.imag) for v in P],
        [int(v.real) + 1j * int(v.imag) for v in Q],
    )


def eval_poly(coefficients, z):
    value = mp.iv.mpc(0, 0)
    for coefficient in coefficients[::-1]:
        value = value * z + mp.iv.mpc(int(coefficient.real), int(coefficient.imag))
    return value


def eval_poly_prime(coefficients, z):
    value = mp.iv.mpc(0, 0)
    for k in range(len(coefficients) - 1, 0, -1):
        value = value * z + mp.iv.mpc(
            k * int(coefficients[k].real), k * int(coefficients[k].imag)
        )
    return value


def eval_K(l: int, z, P, Q):
    return eval_poly(Q, z) + (-1) ** l * mp.iv.exp(2j * z) * eval_poly(P, z)


def eval_Kprime(l: int, z, P, Q):
    return eval_poly_prime(Q, z) + (-1) ** l * mp.iv.exp(2j * z) * (
        eval_poly_prime(P, z) + 2j * eval_poly(P, z)
    )


def lower_abs(interval) -> float:
    lo = float(interval.a)
    hi = float(interval.b)
    if lo > 0:
        return lo * (1.0 - 1e-12)
    if hi < 0:
        return (-hi) * (1.0 - 1e-12)
    return 0.0


def upper_abs(interval) -> float:
    return max(abs(float(interval.a)), abs(float(interval.b))) * (1.0 + 1e-12)


def lower_mod(z) -> float:
    return math.hypot(lower_abs(z.real), lower_abs(z.imag))


def upper_mod(z) -> float:
    return math.hypot(upper_abs(z.real), upper_abs(z.imag))


def interval_from_fraction_bounds(a: Fraction, b: Fraction):
    ia = frac_iv(a)
    ib = frac_iv(b)
    return mp.iv.mpf([ia.a, ib.b])


def z_point(kind: str, parameter: Fraction, radius: Fraction):
    if kind == "real":
        return mp.iv.mpc(frac_iv(parameter), 0)
    if kind == "imag":
        return mp.iv.mpc(0, frac_iv(parameter))
    theta = frac_iv(parameter) * mp.iv.pi / 2
    rad = frac_iv(radius)
    return mp.iv.mpc(rad * mp.iv.cos(theta), rad * mp.iv.sin(theta))


def z_box(kind: str, a: Fraction, b: Fraction, radius: Fraction):
    if kind == "real":
        return mp.iv.mpc(interval_from_fraction_bounds(min(a, b), max(a, b)), 0)
    if kind == "imag":
        return mp.iv.mpc(0, interval_from_fraction_bounds(min(a, b), max(a, b)))
    theta_a = frac_iv(min(a, b)) * mp.iv.pi / 2
    theta_b = frac_iv(max(a, b)) * mp.iv.pi / 2
    theta = mp.iv.mpf([theta_a.a, theta_b.b])
    rad = frac_iv(radius)
    return mp.iv.mpc(rad * mp.iv.cos(theta), rad * mp.iv.sin(theta))


def half_path_length(kind: str, a: Fraction, b: Fraction, radius: Fraction) -> float:
    delta = abs(b - a)
    if kind in ("real", "imag"):
        return float(frac_mp(delta) / 2)
    return float(frac_mp(radius) * mp.pi * frac_mp(delta) / 4)


def add_certified_segments(l: int, kind: str, a: Fraction, b: Fraction,
                           radius: Fraction, P, Q, output: list, depth: int = 0):
    midpoint = (a + b) / 2
    k_mid = eval_K(l, z_point(kind, midpoint, radius), P, Q)
    lower_mid = lower_mod(k_mid)
    derivative_box = eval_Kprime(l, z_box(kind, a, b, radius), P, Q)
    derivative_upper = upper_mod(derivative_box)
    image_radius = derivative_upper * half_path_length(kind, a, b, radius) * (1.0 + 1e-10)
    if lower_mid > 0 and image_radius < ETA * lower_mid:
        output.append((kind, a, b, radius))
        return
    if depth >= 40:
        raise RuntimeError(
            f"Interval contour subdivision failed: l={l}, kind={kind}, "
            f"a={a}, b={b}, lower_mid={lower_mid}, radius={image_radius}"
        )
    add_certified_segments(l, kind, a, midpoint, radius, P, Q, output, depth + 1)
    add_certified_segments(l, kind, midpoint, b, radius, P, Q, output, depth + 1)


def series_L(l: int, z, N: int = 30):
    """Interval Taylor enclosure for L=K/z^(2l+3) at |z|=0.1 endpoints."""
    S = mp.iv.mpc(0, 0)
    T = mp.iv.mpc(0, 0)
    for k in range(N + 1):
        s_k = mp.iv.mpf(1) / (
            2**k * math.factorial(k) * double_factorial(2 * l + 2 * k + 1)
        )
        t_k = mp.iv.mpf(1) / (
            2**k * math.factorial(k) * double_factorial(2 * l + 2 * k + 3)
        )
        S += (-1) ** k * s_k * z ** (2 * k)
        T += (-1) ** k * t_k * z ** (2 * k + 1)
    G = T - 1j * S
    value = 2 * (1j) ** (-(l + 2)) * mp.iv.exp(1j * z) * G

    r = mp.mpf("0.1")
    k = N + 1
    s0 = mp.mpf(1) / (
        2**k * math.factorial(k) * double_factorial(2 * l + 2 * k + 1)
    )
    t0 = mp.mpf(1) / (
        2**k * math.factorial(k) * double_factorial(2 * l + 2 * k + 3)
    )
    ratio = r * r / (2 * (k + 1) * (2 * l + 2 * k + 3))
    tail_g = (s0 * r ** (2 * k) + t0 * r ** (2 * k + 1)) / (1 - ratio)
    tail_l = 2 * mp.e**r * tail_g * (1 + mp.mpf("1e-50"))
    tail_iv = mp.iv.mpf(str(tail_l))
    tail_iv = mp.iv.mpf([-tail_iv.b, tail_iv.b])
    return mp.iv.mpc(value.real + tail_iv, value.imag + tail_iv)


def small_disk_L_bound(l: int) -> dict:
    """Bound |L(z)-L(0)|/|L(0)| on |z|<=sqrt(2)/10 by Taylor majorants."""
    radius = mp.sqrt(2) / 10
    N = 40
    S = T = S_prime = T_prime = mp.mpf(0)
    for k in range(N + 1):
        s_k = mp.mpf(1) / (
            2**k * math.factorial(k) * double_factorial(2 * l + 2 * k + 1)
        )
        t_k = mp.mpf(1) / (
            2**k * math.factorial(k) * double_factorial(2 * l + 2 * k + 3)
        )
        S += s_k * radius ** (2 * k)
        T += t_k * radius ** (2 * k + 1)
        if k:
            S_prime += 2 * k * s_k * radius ** (2 * k - 1)
        T_prime += (2 * k + 1) * t_k * radius ** (2 * k)

    k = N + 1
    s0 = mp.mpf(1) / (
        2**k * math.factorial(k) * double_factorial(2 * l + 2 * k + 1)
    )
    t0 = mp.mpf(1) / (
        2**k * math.factorial(k) * double_factorial(2 * l + 2 * k + 3)
    )
    rho = radius**2 / (2 * (k + 1) * (2 * l + 2 * k + 3))
    tail_S = s0 * radius ** (2 * k) / (1 - rho)
    tail_T = t0 * radius ** (2 * k + 1) / (1 - rho)
    rho_sp = radius**2 / (2 * k * (2 * l + 2 * k + 1))
    first_sp = 2 * k * s0 * radius ** (2 * k - 1)
    tail_S_prime = first_sp / (1 - rho_sp)
    rho_tp = 2 * radius**2 / (2 * (k + 1) * (2 * l + 2 * k + 3))
    first_tp = (2 * k + 1) * t0 * radius ** (2 * k)
    tail_T_prime = first_tp / (1 - rho_tp)

    inflation = 1 + mp.mpf("1e-40")
    g_bound = (S + T + tail_S + tail_T) * inflation
    gp_bound = (S_prime + T_prime + tail_S_prime + tail_T_prime) * inflation
    derivative_bound = 2 * mp.e**radius * (g_bound + gp_bound) * inflation
    l0_abs = mp.mpf(2) / double_factorial(2 * l + 1)
    relative_displacement = derivative_bound * radius / l0_abs
    return {
        "L0_abs": float(l0_abs),
        "Lprime_abs_upper": float(derivative_bound),
        "relative_disk_radius_upper": float(relative_displacement),
        "strictly_below_one": bool(relative_displacement < 1),
        "strictly_below_quarter": bool(relative_displacement < mp.mpf("0.25")),
    }


def eval_poly_mp(coefficients, z):
    value = mp.mpc(0)
    for coefficient in coefficients[::-1]:
        value = value * z + mp.mpc(int(coefficient.real), int(coefficient.imag))
    return value


def eval_poly_prime_mp(coefficients, z):
    value = mp.mpc(0)
    for k in range(len(coefficients) - 1, 0, -1):
        value = value * z + mp.mpc(
            k * int(coefficients[k].real), k * int(coefficients[k].imag)
        )
    return value


def eval_Kprime_mp(l: int, z, P, Q):
    return eval_poly_prime_mp(Q, z) + (-1) ** l * mp.exp(2j * z) * (
        eval_poly_prime_mp(P, z) + 2j * eval_poly_mp(P, z)
    )


def interval_root_isolation(l: int, guess: tuple[float, float], radius: str = "1e-18"):
    """Krawczyk inclusion for one simple complex zero of K_l."""
    P, Q = polynomial_coefficients(l)
    zfun = lambda z: mp.besselj(l + 1.5, z) - 1j * mp.besselj(l + 0.5, z)
    root = mp.findroot(zfun, mp.mpc(*guess), tol=mp.mpf("1e-70"), verify=True)
    x_text = mp.nstr(mp.re(root), 75)
    y_text = mp.nstr(mp.im(root), 75)
    x_center = mp.mpf(x_text)
    y_center = mp.mpf(y_text)
    r = mp.mpf(radius)

    x_box = mp.iv.mpf([mp.nstr(x_center - r, 75), mp.nstr(x_center + r, 75)])
    y_box = mp.iv.mpf([mp.nstr(y_center - r, 75), mp.nstr(y_center + r, 75)])
    z_box = mp.iv.mpc(x_box, y_box)
    midpoint = mp.iv.mpc(mp.iv.mpf(x_text), mp.iv.mpf(y_text))
    f_mid = eval_K(l, midpoint, P, Q)
    derivative_box = eval_Kprime(l, z_box, P, Q)

    P_mp = [mp.mpc(int(v.real), int(v.imag)) for v in P]
    Q_mp = [mp.mpc(int(v.real), int(v.imag)) for v in Q]
    derivative_mid = eval_Kprime_mp(l, mp.mpc(x_center, y_center), P_mp, Q_mp)
    a = mp.re(derivative_mid)
    b = mp.im(derivative_mid)
    denominator = a * a + b * b
    C11 = mp.iv.mpf(mp.nstr(a / denominator, 75))
    C12 = mp.iv.mpf(mp.nstr(b / denominator, 75))
    C21 = mp.iv.mpf(mp.nstr(-b / denominator, 75))
    C22 = mp.iv.mpf(mp.nstr(a / denominator, 75))

    da, db = derivative_box.real, derivative_box.imag
    CD11 = C11 * da + C12 * db
    CD12 = -C11 * db + C12 * da
    CD21 = C21 * da + C22 * db
    CD22 = -C21 * db + C22 * da
    M11, M12 = 1 - CD11, -CD12
    M21, M22 = -CD21, 1 - CD22

    x_base = mp.iv.mpf(x_text) - C11 * f_mid.real - C12 * f_mid.imag
    y_base = mp.iv.mpf(y_text) - C21 * f_mid.real - C22 * f_mid.imag
    delta = mp.iv.mpf([mp.nstr(-r, 75), mp.nstr(r, 75)])
    image_x = x_base + M11 * delta + M12 * delta
    image_y = y_base + M21 * delta + M22 * delta
    inside = (
        image_x.a > x_box.a and image_x.b < x_box.b
        and image_y.a > y_box.a and image_y.b < y_box.b
    )
    q_box = 1 + (x_box / y_box) ** 2
    return {
        "center_real": x_text,
        "center_imag": y_text,
        "box_radius": radius,
        "krawczyk_image_real": [str(image_x.a), str(image_x.b)],
        "krawczyk_image_imag": [str(image_y.a), str(image_y.b)],
        "krawczyk_strictly_inside_box": bool(inside),
        "Kprime_at_center_abs": mp.nstr(abs(derivative_mid), 10),
        "F_root_residual": mp.nstr(abs(zfun(root)), 8),
        "q_fold_interval": [mp.nstr(mp.mpf(q_box.a), 60), mp.nstr(mp.mpf(q_box.b), 60)],
    }


def certify_sector(l: int, radius: Fraction) -> dict:
    P, Q = polynomial_coefficients(l)
    segments = []
    piece_counts = {}
    for kind, a, b, r in (
        ("real", EPS, radius, radius),
        ("arc", Fraction(0), Fraction(1), radius),
        ("imag", radius, EPS, radius),
    ):
        before = len(segments)
        add_certified_segments(l, kind, a, b, r, P, Q, segments)
        piece_counts[kind] = len(segments) - before

    total_phase = mp.iv.mpf(0)
    for kind, a, b, r in segments:
        K_a = eval_K(l, z_point(kind, a, r), P, Q)
        K_b = eval_K(l, z_point(kind, b, r), P, Q)
        total_phase += mp.iv.arg(K_b / K_a)

    z_imag = mp.iv.mpc(0, frac_iv(EPS))
    z_real = mp.iv.mpc(frac_iv(EPS), 0)
    L_imag = series_L(l, z_imag)
    L_real = series_L(l, z_real)
    total_phase += -(2 * l + 3) * mp.iv.pi / 2 + mp.iv.arg(L_real / L_imag)

    winding = total_phase / (2 * mp.iv.pi)
    lo, hi = float(winding.a), float(winding.b)
    integer = round((lo + hi) / 2)
    small_disk = small_disk_L_bound(l)
    return {
        "l": l,
        "j": l + 0.5,
        "quarter_disk_radius": float(frac_mp(radius)),
        "adaptive_outer_contour_cells": len(segments),
        "cells_by_piece": piece_counts,
        "winding_interval": [lo, hi],
        "winding_interval_decimal": [str(winding.a), str(winding.b)],
        "unique_integer_winding": integer,
        "interval_contains_unique_integer": bool(lo > integer - 0.5 and hi < integer + 0.5),
        "small_origin_disk": small_disk,
    }


def main() -> dict:
    results = []
    for l, radius in CERTIFIED_RADII.items():
        start = time.time()
        row = certify_sector(l, radius)
        row["elapsed_seconds"] = time.time() - start
        row["roots_found_by_newton"] = [
            {"x": x, "y": y, "q_fold": q} for x, y, q in ROOTS[l]
        ]
        row["krawczyk_root_isolations"] = [
            interval_root_isolation(l, (x, y)) for x, y, _ in ROOTS[l]
        ]
        row["root_count_matches_newton"] = (
            row["unique_integer_winding"] == len(ROOTS[l])
        )
        row["all_root_boxes_isolated"] = all(
            box["krawczyk_strictly_inside_box"]
            for box in row["krawczyk_root_isolations"]
        )
        q_intervals = [
            [mp.mpf(box["q_fold_interval"][0]), mp.mpf(box["q_fold_interval"][1])]
            for box in row["krawczyk_root_isolations"]
        ]
        row["first_fold_q_interval_is_strictly_below_next"] = (
            len(q_intervals) == 1 or q_intervals[0][1] < min(q[0] for q in q_intervals[1:])
        )
        results.append(row)

    result = {
        "status": "interval-enclosed argument-principle count for l=0,1,2; global first-fold localization under stated tail bounds",
        "fold_function": "F_l(z)=j_(l+1)(z)-i*j_l(z), z=x+i y, x>0,y>0",
        "auxiliary_entire_function": "K_l(z)=Q_l(z)+(-1)^l exp(2iz)P_l(z)",
        "tail_bound_method": (
            "Explicit finite Laurent polynomials A_l,B_l from spherical-Hankel formulas; "
            "at a fold exp(-2y)=|B_l/A_l| and |B_l/A_l|>=K/r for r>=r0."
        ),
        "tail_bounds_l0_to_l3": TAIL_DATA,
        "quarter_disk_radii_certified": {str(l): float(frac_mp(r)) for l, r in CERTIFIED_RADII.items()},
        "interval_method": (
            "mpmath.iv outward interval enclosures of K and K' on each contour cell; "
            "if sup|K'|*half_path_length < 0.95*lower|K(mid)|, the image cell lies "
            "in a disk excluding zero and the principal endpoint phase equals its continuous phase increment."
        ),
        "inner_arc_and_origin": (
            "K=2*i^(-(l+2))*z^(2l+3)*exp(iz)*G_l(z). A Taylor majorant shows "
            "L=K/z^(2l+3) remains in a disk about L(0) of relative radius <0.25 "
            "throughout |z|<=sqrt(2)/10; hence there are no nonzero roots near the origin."
        ),
        "interval_counts": results,
        "scope": [
            "The interval-enclosed zero count is completed for l=0,1,2 only.",
            "For these sectors, the counted root sets contain respectively 1,2,3 nonzero first-quadrant zeros, and the smallest interval-isolated q_fold is the listed low-u candidate.",
            "The analytic tail bound confines any root with q_fold no larger than the candidate to the counted quarter-disk.",
            "The l=3 tail bound is recorded, but a corresponding interval zero count is not claimed by this script.",
            "This is a mathematical result for the ideal continuum spherical hard-wall model; it does not establish a novel material prediction."
        ],
    }
    output = ROOT / "research_data" / "global_first_fold_low_sectors.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps([
        {"j": row["j"], "winding": row["winding_interval"],
         "integer": row["unique_integer_winding"],
         "cells": row["adaptive_outer_contour_cells"],
         "small_disk_ratio": row["small_origin_disk"]["relative_disk_radius_upper"]}
        for row in results
    ], indent=2))
    if not all(
        row["interval_contains_unique_integer"]
        and row["root_count_matches_newton"]
        and row["all_root_boxes_isolated"]
        and row["first_fold_q_interval_is_strictly_below_next"]
        and row["small_origin_disk"]["strictly_below_quarter"]
        for row in results
    ):
        raise RuntimeError("One or more interval proof checks failed")
    return result


if __name__ == "__main__":
    main()
