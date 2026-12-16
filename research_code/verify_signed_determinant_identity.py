#!/usr/bin/env python3
"""Cross-sector check of the signed-determinant conjugacy identity.

Run from the repository root:
    python research_code/verify_signed_determinant_identity.py

For q=19 the bulk k^2 roots are complex conjugates over the tested energy
range. This script verifies |signed determinant| = normalized residual over
several j values, both parities, energies, and radii.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti import TIModel, determinant_residual, signed_determinant_residual

ROOT = Path(__file__).resolve().parents[1]
ENERGIES = (-1.8, -0.4, 0.0, 0.9, 1.8)
RADII = (0.9, 1.6, 2.8)
TWICE_J_VALUES = (1, 3, 5, 7, 9)


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=4.75)
    cases = []
    max_abs_difference = 0.0
    max_relative_difference = 0.0
    for twice_j in TWICE_J_VALUES:
        j = twice_j / 2
        for parity in (-1, 1):
            for energy in ENERGIES:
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
                            "Conjugacy mismatch at "
                            f"j={j}, parity={parity}, E={energy}, R={radius}: "
                            f"|signed|={abs(signed):.16g}, F={residual:.16g}"
                        )
                    max_abs_difference = max(max_abs_difference, difference)
                    max_relative_difference = max(max_relative_difference, relative)
                    cases.append({
                        "j": j, "parity": parity, "energy": energy,
                        "radius": radius, "signed_residual": signed,
                        "absolute_residual": residual,
                        "absolute_magnitude_difference": difference,
                    })

    result = {
        "status": "PASS",
        "date": "2026-12-15",
        "model": model.to_dict(),
        "case_count": len(cases),
        "j_values": [value / 2 for value in TWICE_J_VALUES],
        "parities": [-1, 1],
        "energies": list(ENERGIES),
        "radii": list(RADII),
        "max_absolute_magnitude_difference": max_abs_difference,
        "max_relative_magnitude_difference": max_relative_difference,
        "cases": cases,
        "scope": (
            "This checks the signed/absolute determinant identity for 150 "
            "selected points on the complex-conjugate bulk-root branch. It "
            "does not validate real-root or confluent branches and is not a "
            "root-count or completeness proof."
        ),
        "reproduction": "python research_code/verify_signed_determinant_identity.py",
    }
    output = ROOT / "research_data" / "signed_determinant_identity_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        key: value for key, value in result.items() if key != "cases"
    }, indent=2))
    return result


if __name__ == "__main__":
    main()
