#!/usr/bin/env python3
"""Reproducible convergence example for the packaged radial FD solver.

Run from the repository root:
    python research_code/verify_toolkit_convergence.py

The benchmark is a known j=1/2, E=0 hard-wall radius in the q=19 model.
The finite-difference eigenvalue should approach zero as the radial grid is
refined. This is a software/numerical convergence check, not a new physics
claim or a rigorous error bound.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

from superatom_ti import TIModel, convergence_study, determinant_residual

ROOT = Path(__file__).resolve().parents[1]


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=4.75)
    radius = 1.5968885466001494
    exact_residual = determinant_residual(model, 0.0, 0.5, 1, radius)
    study = convergence_study(
        model, j=0.5, parity=1, radius=radius,
        energy_min=-0.3, energy_max=0.3,
        grid_sizes=(80, 160, 320),
    )
    if study["status"] != "converged_grid_comparison":
        raise AssertionError(f"Unexpected convergence status: {study['status']}")
    if study["level_counts"] != [1, 1, 1]:
        raise AssertionError(f"Expected one level on every grid: {study['level_counts']}")

    row = study["level_convergence"][0]
    energies = row["energies_by_grid"]
    order = row["observed_order_estimate"]
    if not all(math.isfinite(x) for x in energies):
        raise AssertionError("Non-finite finite-difference eigenvalue")
    if abs(energies[-1]) >= abs(energies[0]):
        raise AssertionError(f"Grid refinement did not reduce benchmark error: {energies}")
    if order is None or not 1.2 <= order <= 2.8:
        raise AssertionError(f"Unexpected observed convergence order: {order}")

    result = {
        "status": "PASS",
        "benchmark": {
            "model": model.to_dict(),
            "j": 0.5,
            "parity": 1,
            "radius": radius,
            "exact_energy": 0.0,
            "exact_determinant_residual": exact_residual,
        },
        "finite_difference": {
            "grid_sizes": study["grid_sizes"],
            "level_counts": study["level_counts"],
            "eigenvalues": energies,
            "adjacent_absolute_differences": row["adjacent_absolute_differences"],
            "observed_order_estimate": order,
            "richardson_limit_estimate_assuming_second_order": row[
                "richardson_limit_estimate_assuming_second_order"
            ],
        },
        "scope": (
            "The example checks convergence for one benchmark level. The observed "
            "order and Richardson estimate are diagnostics, not rigorous error bounds."
        ),
    }
    output = ROOT / "research_data" / "toolkit_convergence_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    main()
