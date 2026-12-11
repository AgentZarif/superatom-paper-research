#!/usr/bin/env python3
"""Regression test for the repeated-root limit in code/ti_exact.py.

At A^2=4BM and E=0 the two bulk k^2 roots coincide. The old normalized
secular residual returned zero for every radius because both its determinant
and root-separation factor vanished. The current implementation evaluates
the confluent divided-difference limit instead.

This test checks (i) positivity/finite values at the exact equality, and
(ii) continuity against the original two-root expression as q=4BM/A^2
approaches one from both sides. It covers both parity sectors and several
angular momenta/radii. Run from the repository root.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import ti_exact  # noqa: E402

A = B = 1.0
J2_VALUES = (1, 3, 5, 7, 9, 11)
PARITIES = (-1, 1)
RADII = (0.1, 0.7, 1.7, 3.2, 5.0, 9.0)
Q_OFFSETS = (1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-9, 1e-11)


def main() -> dict:
    equality_rows = []
    continuity_rows = []
    min_equality_residual = math.inf
    max_equality_residual = 0.0
    max_abs_error_by_offset = {str(x): 0.0 for x in Q_OFFSETS}
    comparisons = 0

    for j2 in J2_VALUES:
        for parity in PARITIES:
            for radius in RADII:
                exact = float(ti_exact.F(0.0, j2, parity, 0.25, A, B, radius))
                if not math.isfinite(exact) or exact <= 0.0:
                    raise AssertionError(
                        f"Equality residual is not finite/positive: j2={j2}, "
                        f"P={parity}, R={radius}, F={exact}"
                    )
                min_equality_residual = min(min_equality_residual, exact)
                max_equality_residual = max(max_equality_residual, exact)
                equality_rows.append({
                    "j": j2 / 2.0,
                    "j2": j2,
                    "parity": parity,
                    "R": radius,
                    "F_at_q1": exact,
                })

                for offset in Q_OFFSETS:
                    for side in (-1, 1):
                        q = 1.0 + side * offset
                        value = float(ti_exact.F(
                            0.0, j2, parity, q / 4.0, A, B, radius
                        ))
                        error = abs(value - exact)
                        if not math.isfinite(value):
                            raise AssertionError(
                                f"Non-finite near-equality residual at q={q}: "
                                f"j2={j2}, P={parity}, R={radius}"
                            )
                        max_abs_error_by_offset[str(offset)] = max(
                            max_abs_error_by_offset[str(offset)], error
                        )
                        comparisons += 1
                        if offset == Q_OFFSETS[-1] and error > 1e-6:
                            raise AssertionError(
                                f"Continuity failure at q={q}: error={error}, "
                                f"j2={j2}, P={parity}, R={radius}"
                            )
                        continuity_rows.append({
                            "j": j2 / 2.0,
                            "parity": parity,
                            "R": radius,
                            "q": q,
                            "F": value,
                            "F_at_q1": exact,
                            "absolute_difference": error,
                        })

    result = {
        "status": "PASS",
        "test": "confluent repeated-root limit for ti_exact.F",
        "parameters": {"A": A, "B": B, "q_equality": 1.0, "E": 0.0},
        "coverage": {
            "j": [j / 2.0 for j in J2_VALUES],
            "parities": list(PARITIES),
            "radii": list(RADII),
            "q_offsets_each_side": list(Q_OFFSETS),
            "equality_cases": len(equality_rows),
            "continuity_comparisons": comparisons,
        },
        "equality_residual_range": [min_equality_residual, max_equality_residual],
        "maximum_absolute_difference_by_q_offset": max_abs_error_by_offset,
        "maximum_absolute_difference_at_q_offset_1e-7": max_abs_error_by_offset[str(1e-7)],
        "interpretation": (
            "The confluent branch returns finite, strictly positive residuals at q=1; "
            "the existing two-root normalization converges to the same values from "
            "both q<1 and q>1. The former all-radii false-zero is removed."
        ),
        "equality_samples": equality_rows,
        "continuity_samples": continuity_rows,
    }
    output = ROOT / "research_data" / "confluent_ti_exact_limit_check.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": result["status"],
        "equality_cases": len(equality_rows),
        "continuity_comparisons": comparisons,
        "equality_residual_range": result["equality_residual_range"],
        "max_difference_by_offset": max_abs_error_by_offset,
    }, indent=2))
    return result


if __name__ == "__main__":
    main()
