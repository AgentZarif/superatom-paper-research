#!/usr/bin/env python3
"""Compare the packaged banded radial operator with the archived dense builder.

Usage from the extracted historical project directory:
    python /path/to/repository/research_code/verify_toolkit_fd_operator.py .

This checks the new compact band assembly against the original ti_sphere
operator, independently of the exact Bessel determinant.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import eig_banded

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd().resolve()
if not (SOURCE_ROOT / "code" / "ti_sphere.py").exists():
    raise SystemExit(f"Expected archived code/ti_sphere.py under {SOURCE_ROOT}")

sys.path.insert(0, str(SOURCE_ROOT))
sys.path.insert(0, str(SOURCE_ROOT / "code"))
sys.path.insert(0, str(REPOSITORY_ROOT))

from superatom_ti import TIModel, finite_difference_levels  # noqa: E402
import ti_sphere  # noqa: E402


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=4.75)
    radius = 1.7
    energy_min, energy_max = -0.8, 0.8
    cases = []
    max_difference = 0.0

    for n in (30, 60, 100, 160):
        for j2 in (1, 3, 5, 7):
            for parity in (-1, 1):
                H, _ = ti_sphere.sector_H(
                    j2, parity, model.M, model.A, model.B, radius, n
                )
                old_band, _ = ti_sphere._to_band(H)
                old_values = eig_banded(
                    old_band, lower=True, eigvals_only=True, select="v",
                    select_range=(energy_min, energy_max),
                )
                new_result = finite_difference_levels(
                    model, j2 / 2.0, parity, radius,
                    energy_min, energy_max, n=n,
                )
                new_values = np.asarray(new_result["energies"], dtype=float)

                if len(old_values) != len(new_values):
                    raise AssertionError(
                        f"Level count differs for n={n}, j={j2/2}, P={parity}: "
                        f"old={len(old_values)}, new={len(new_values)}"
                    )
                difference = (
                    float(np.max(np.abs(old_values - new_values)))
                    if len(old_values) else 0.0
                )
                max_difference = max(max_difference, difference)
                if difference > 2e-10:
                    raise AssertionError(
                        f"Operator mismatch for n={n}, j={j2/2}, P={parity}: "
                        f"max difference={difference}"
                    )
                cases.append({
                    "n": n, "j": j2 / 2.0, "parity": parity,
                    "levels_in_window": len(new_values),
                    "maximum_absolute_difference": difference,
                })

    result = {
        "status": "PASS",
        "validation": "compact package band matrix versus archived dense radial Hamiltonian",
        "model": model.to_dict(),
        "radius": radius,
        "energy_window": [energy_min, energy_max],
        "cases": len(cases),
        "maximum_absolute_difference": max_difference,
        "interpretation": (
            "The compact banded operator reproduces the archived independent "
            "radial finite-difference Hamiltonian for every tested grid, angular "
            "sector, and parity. This validates implementation equivalence, not "
            "continuum convergence or physical novelty."
        ),
        "samples": cases,
    }
    output = REPOSITORY_ROOT / "research_data" / "toolkit_fd_operator_equivalence_summary.json"
    output.write_text(json.dumps({
        "status": result["status"],
        "validation": result["validation"],
        "model": result["model"],
        "radius": result["radius"],
        "energy_window": result["energy_window"],
        "cases": result["cases"],
        "grid_sizes": [30, 60, 100, 160],
        "angular_momenta": [0.5, 1.5, 2.5, 3.5],
        "parities": [-1, 1],
        "maximum_absolute_difference": result["maximum_absolute_difference"],
        "interpretation": result["interpretation"],
    }, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    main()
