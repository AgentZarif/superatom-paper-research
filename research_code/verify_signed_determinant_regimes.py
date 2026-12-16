#!/usr/bin/env python3
"""Stress-test the signed determinant identity across several q>1 regimes.

Run from the repository root:
    python research_code/verify_signed_determinant_regimes.py

This checks |signed residual| = existing normalized residual inside the
complex-conjugate bulk-root branch, and verifies rejection near confluence.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti import (
    TIModel, _exact, determinant_residual, signed_determinant_residual,
)

ROOT = Path(__file__).resolve().parents[1]
Q_VALUES = (1.001, 1.1, 2.0, 4.0, 19.0, 50.0)
J_VALUES = (0.5, 1.5, 3.5)
PARITIES = (-1, 1)
RADII = (0.8, 1.7, 3.0)


def main() -> dict:
    cases = []
    max_absolute_difference = 0.0
    max_relative_difference = 0.0
    minimum_relative_root_separation = float("inf")
    for q in Q_VALUES:
        model = TIModel(A=1.0, B=1.0, M=q / 4.0)
        energies = (0.0, 0.25 * (q - 1.0) ** 0.5, -0.25 * (q - 1.0) ** 0.5)
        for j in J_VALUES:
            for parity in PARITIES:
                for energy in energies:
                    for radius in RADII:
                        signed = signed_determinant_residual(
                            model, energy, j, parity, radius
                        )
                        residual = determinant_residual(
                            model, energy, j, parity, radius
                        )
                        difference = abs(abs(signed) - residual)
                        relative = difference / max(residual, 1e-300)
                        if difference > max(1e-12, 1e-9 * residual):
                            raise AssertionError(
                                f"Identity mismatch q={q}, j={j}, P={parity}, "
                                f"E={energy}, R={radius}: "
                                f"|signed|={abs(signed)}, F={residual}"
                            )
                        discriminant = (
                            (2 * model.M * model.B - model.A**2) ** 2
                            - 4 * model.B**2 * (model.M**2 - energy**2)
                        )
                        k2_roots, _ = _exact.k_roots(
                            energy, model.M, model.A, model.B
                        )
                        separation = abs(k2_roots[0] - k2_roots[1]) / (
                            abs(k2_roots[0]) + abs(k2_roots[1]) + 1e-300
                        )
                        minimum_relative_root_separation = min(
                            minimum_relative_root_separation, separation
                        )
                        cases.append({
                            "q": q, "j": j, "parity": parity,
                            "energy": energy, "radius": radius,
                            "signed_residual": signed,
                            "absolute_residual": residual,
                            "absolute_magnitude_difference": difference,
                            "relative_root_separation": separation,
                            "bulk_discriminant": discriminant,
                        })
                        max_absolute_difference = max(max_absolute_difference, difference)
                        max_relative_difference = max(max_relative_difference, relative)

    near_critical = TIModel(A=1.0, B=1.0, M=(1.0 + 1e-12) / 4.0)
    try:
        signed_determinant_residual(near_critical, 0.0, 0.5, 1, 1.5)
    except ValueError as exc:
        if "near-confluent" not in str(exc):
            raise
        near_critical_rejection = {
            "status": "expected_rejection",
            "q": 4.0 * near_critical.B * near_critical.M / near_critical.A**2,
            "message": str(exc),
        }
    else:
        raise AssertionError("Near-confluent point was not rejected")

    result = {
        "status": "PASS",
        "date": "2026-12-16",
        "case_count": len(cases),
        "q_values": list(Q_VALUES),
        "j_values": list(J_VALUES),
        "parities": list(PARITIES),
        "radii": list(RADII),
        "max_absolute_magnitude_difference": max_absolute_difference,
        "max_relative_magnitude_difference": max_relative_difference,
        "minimum_relative_bulk_root_separation": minimum_relative_root_separation,
        "near_critical_rejection": near_critical_rejection,
        "cases": cases,
        "scope": (
            "Tests the signed/absolute determinant identity at 324 selected "
            "points across q>1, and checks rejection near q=1 confluence. "
            "It does not validate real-root or coincident zero-wave-number "
            "branches and is not a root-count or completeness proof."
        ),
        "reproduction": "python research_code/verify_signed_determinant_regimes.py",
    }
    output = ROOT / "research_data" / "signed_determinant_regimes_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "cases"}, indent=2))
    return result


if __name__ == "__main__":
    main()
