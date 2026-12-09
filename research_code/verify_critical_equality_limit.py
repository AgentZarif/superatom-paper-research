#!/usr/bin/env python3
"""Verify the confluent zero-energy determinant at A^2 = 4 B M.

The ordinary two-root determinant has identical radial columns at the
critical equality. Its first divided-difference limit is an adjacent-order
Wronskian. This script checks that limit numerically and documents why the
archived sep-normalization ti_exact.F cannot be used at the equality point.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.special import ive, spherical_in

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import ti_exact  # noqa: E402


def ratio_i_next_over_i(l: int, x: float) -> float:
    """i_(l+1)(x)/i_l(x) = I_(nu+1)(x)/I_nu(x), nu=l+1/2."""
    nu = l + 0.5
    return float(ive(nu + 1.0, x) / ive(nu, x))


def ratio_derivative(l: int, x: float) -> float:
    """Derivative from the modified-Bessel Riccati equation."""
    r = ratio_i_next_over_i(l, x)
    return float(1.0 - (2.0 * l + 2.0) * r / x - r * r)


def confluent_wronskian(l: int, radius: float, A: float = 1.0,
                        B: float = 1.0) -> tuple[float, float]:
    """Return ordered and reversed adjacent-order confluent determinants."""
    p0 = A / (2.0 * B)
    x = p0 * radius
    il = float(spherical_in(l, x))
    il1 = float(spherical_in(l + 1, x))
    dil = float(spherical_in(l, x, derivative=True))
    dil1 = float(spherical_in(l + 1, x, derivative=True))
    ordered = radius * (dil * il1 - il * dil1)
    reversed_ = radius * (dil1 * il - il1 * dil)
    return ordered, reversed_


def divided_difference(l: int, radius: float, eps: float,
                        A: float = 1.0, B: float = 1.0) -> float:
    """D/(p_+-p_-) approaching the critical Wronskian."""
    p0 = A / (2.0 * B)
    delta = eps * p0
    p_plus, p_minus = p0 + delta, p0 - delta
    d = (
        spherical_in(l, p_plus * radius)
        * spherical_in(l + 1, p_minus * radius)
        - spherical_in(l, p_minus * radius)
        * spherical_in(l + 1, p_plus * radius)
    )
    return float(d / (p_plus - p_minus))


def main() -> dict:
    ratio_rows = []
    for l in range(13):
        xs = np.geomspace(1e-3, 80.0, 400)
        derivs = np.asarray([ratio_derivative(l, float(x)) for x in xs])
        ratio_rows.append({
            "l": l,
            "nu": l + 0.5,
            "minimum_sampled_ratio_derivative": float(np.min(derivs)),
            "all_sampled_derivatives_positive": bool(np.all(derivs > 0.0)),
        })

    limit_rows = []
    for l in (0, 1, 2, 5, 10):
        for radius in (0.1, 1.0, 2.0, 5.0, 10.0):
            ordered, reversed_ = confluent_wronskian(l, radius)
            row = {
                "l": l, "j": l + 0.5, "R": radius,
                "wronskian_ordered": ordered,
                "wronskian_reversed": reversed_,
                "reverse_sum": ordered + reversed_,
                "divided_differences": {},
            }
            for eps in (1e-2, 1e-3, 1e-4, 1e-5):
                val = divided_difference(l, radius, eps)
                row["divided_differences"][f"relative_root_split_{eps:g}"] = val
            last = row["divided_differences"]["relative_root_split_1e-05"]
            row["relative_error_at_1e-5"] = (
                abs(last - ordered) / max(abs(ordered), 1e-300)
            )
            limit_rows.append(row)

    false_zero_samples = []
    for j2, parity in ((1, 1), (1, -1), (3, -1), (3, 1), (5, 1), (5, -1)):
        for radius in (0.1, 1.0, 5.0, 10.0):
            false_zero_samples.append({
                "j2": j2, "parity": parity, "R": radius,
                "ti_exact_F_at_q1": float(
                    ti_exact.F(0.0, j2, parity, 0.25, 1.0, 1.0, radius)
                ),
            })

    result = {
        "status": "analytic confluent-limit proof supported by numerical checks",
        "critical_condition": "A^2=4BM, A,B,M>0",
        "p0": "A/(2B)=sqrt(M/B)",
        "confluent_boundary_determinant":
            "R*[i_l'(x)*i_(l+1)(x)-i_l(x)*i_(l+1)'(x)], x=p0*R",
        "wronskian_identity":
            "ordered=-R*i_l(x)^2*d/dx[i_(l+1)(x)/i_l(x)]; reversed=-ordered",
        "monotonicity_input":
            "I_(nu+1)(x)/I_nu(x) strictly increasing for x>0 and nu>=-1/2; here nu=l+1/2>=1/2",
        "ratio_derivative_checks_l0_to12": ratio_rows,
        "divided_difference_checks": limit_rows,
        "archived_exact_solver_at_equality": {
            "sample_count": len(false_zero_samples),
            "all_return_zero": all(
                r["ti_exact_F_at_q1"] == 0.0 for r in false_zero_samples
            ),
            "samples": false_zero_samples,
            "interpretation":
                "The current sep-normalization is singular when the two roots coincide; zero is not a physical eigenvalue test at q=1.",
        },
        "caveats": [
            "The monotonicity theorem supplies the strict sign analytically; numerical samples only check implementation and limiting algebra.",
            "The proof concerns the ideal continuum hard-wall model and does not address other boundary conditions.",
        ],
    }
    out = ROOT / "research_data" / "critical_equality_limit_check.json"
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "minimum_ratio_derivative_sampled": min(
            r["minimum_sampled_ratio_derivative"] for r in ratio_rows
        ),
        "all_ratio_derivative_samples_positive": all(
            r["all_sampled_derivatives_positive"] for r in ratio_rows
        ),
        "maximum_divided_difference_relative_error_eps_1e-5": max(
            r["relative_error_at_1e-5"] for r in limit_rows
        ),
        "ordered_wronskian_all_negative": all(
            r["wronskian_ordered"] < 0 for r in limit_rows
        ),
        "reversed_wronskian_all_positive": all(
            r["wronskian_reversed"] > 0 for r in limit_rows
        ),
        "archived_exact_solver_false_zeros":
            result["archived_exact_solver_at_equality"]["all_return_zero"],
    }, indent=2))
    return result


if __name__ == "__main__":
    main()
