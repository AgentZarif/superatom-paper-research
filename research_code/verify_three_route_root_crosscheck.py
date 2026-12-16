#!/usr/bin/env python3
"""Cross-check q=19 energy candidates using three independent numerical routes.

Run from the repository root:
    python research_code/verify_three_route_root_crosscheck.py

Routes:
1. Adaptive minima of the non-negative exact determinant residual.
2. Sign changes of the signed determinant on a uniform energy grid.
3. Eigenvalues of the independently assembled radial finite-difference matrix.

Empty selected windows are not proofs of absence outside the stated interval.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti import (
    TIModel, determinant_residual, finite_difference_levels,
    scan_energy_levels, scan_sign_change_candidates,
)

ROOT = Path(__file__).resolve().parents[1]
RADIUS = 1.5968885466001494
ENERGY_WINDOW = (-0.8, 0.8)
GRID_SIZES = (80, 160, 320)
SECTORS = ((0.5, -1), (0.5, 1), (1.5, -1), (1.5, 1))


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=4.75)
    reports = []
    for j, parity in SECTORS:
        exact = scan_energy_levels(
            model, j, parity, RADIUS, *ENERGY_WINDOW,
            samples=401, tolerance=1e-7, strategy="adaptive",
        )
        signed = scan_sign_change_candidates(
            model, j, parity, "energy", *ENERGY_WINDOW,
            radius=RADIUS, samples=401,
        )
        fd_reports = [
            finite_difference_levels(
                model, j, parity, RADIUS, *ENERGY_WINDOW, n=n,
            )
            for n in GRID_SIZES
        ]
        exact_energies = [row["energy"] for row in exact["candidates"]]
        signed_energies = [row["position"] for row in signed["candidates"]]
        fd_energies = [row["energies"] for row in fd_reports]
        counts = {
            "adaptive_residual_scan": len(exact_energies),
            "signed_crossing_scan": len(signed_energies),
            "finite_difference_by_grid": [
                {"n": n, "count": len(values)}
                for n, values in zip(GRID_SIZES, fd_energies)
            ],
        }
        all_counts_equal = (
            len(set([counts["adaptive_residual_scan"], counts["signed_crossing_scan"]]
                    + [row["count"] for row in counts["finite_difference_by_grid"]])) == 1
        )
        if not all_counts_equal:
            raise AssertionError(
                f"Three-route count disagreement for (j={j}, P={parity}): {counts}"
            )

        rows = []
        for index in range(len(exact_energies)):
            exact_energy = float(exact_energies[index])
            signed_energy = float(signed_energies[index])
            fd_values = [float(values[index]) for values in fd_energies]
            exact_signed_residual = determinant_residual(
                model, exact_energy, j, parity, RADIUS
            )
            fd_residuals = [
                determinant_residual(model, value, j, parity, RADIUS)
                for value in fd_values
            ]
            rows.append({
                "spectral_index": index,
                "adaptive_exact_energy": exact_energy,
                "adaptive_exact_residual": exact_signed_residual,
                "signed_scan_energy": signed_energy,
                "signed_scan_absolute_energy_difference": abs(exact_energy - signed_energy),
                "finite_difference_energies": [
                    {"n": n, "energy": value, "exact_determinant_residual": residual}
                    for n, value, residual in zip(GRID_SIZES, fd_values, fd_residuals)
                ],
                "finest_fd_minus_adaptive_exact": fd_values[-1] - exact_energy,
            })
            if abs(exact_energy - signed_energy) > 1e-8:
                raise AssertionError("Adaptive and signed exact methods disagree on energy")
            if abs(fd_values[-1] - exact_energy) > 1e-3:
                raise AssertionError("Finest finite-difference level differs by more than 1e-3")

        reports.append({
            "sector": {"j": j, "parity": parity},
            "counts": counts,
            "all_method_counts_equal": all_counts_equal,
            "status": "all_three_methods_returned_matching_counts",
            "adaptive_scan": exact,
            "signed_scan": signed,
            "finite_difference_by_grid": fd_reports,
            "matched_levels": rows,
            "interpretation": (
                "All three methods returned no levels in the selected window."
                if not rows else
                "All three methods returned the same selected-window count and matched the reported energies within the stated checks."
            ),
        })

    result = {
        "status": "PASS",
        "date": "2026-12-16",
        "model": model.to_dict(),
        "radius": RADIUS,
        "energy_window": list(ENERGY_WINDOW),
        "finite_difference_grid_sizes": list(GRID_SIZES),
        "sector_reports": reports,
        "scope": (
            "This compares three numerical routes on four selected sectors "
            "and one fixed q=19 radius. It is a selected-window cross-check, "
            "not a certified complete root count. Finite-difference values "
            "remain discretized approximations."
        ),
        "reproduction": "python research_code/verify_three_route_root_crosscheck.py",
    }
    output = ROOT / "research_data" / "three_route_root_crosscheck_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": result["status"],
        "model": result["model"],
        "radius": result["radius"],
        "energy_window": result["energy_window"],
        "sectors": [
            {"sector": row["sector"], "counts": row["counts"],
             "status": row["status"], "matched_levels": row["matched_levels"]}
            for row in reports
        ],
        "scope": result["scope"],
        "reproduction": result["reproduction"],
    }, indent=2))
    return result


if __name__ == "__main__":
    main()
