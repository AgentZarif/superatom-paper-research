#!/usr/bin/env python3
"""Multi-radius four-route q=19 energy-root consistency study.

Run from the repository root:
    python research_code/verify_argument_principle_sweep.py

The study requires agreement among the complex contour winding, adaptive
residual minima, signed crossings, and three independent FD grids over four
selected radii. Counts are numerical diagnostics, not certified proofs.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti import (
    TIModel, argument_principle_study, finite_difference_levels,
    scan_energy_levels, scan_sign_change_candidates,
)

ROOT = Path(__file__).resolve().parents[1]
RADII = (1.5, 1.5968885466001494, 1.8, 2.0)
SECTORS = ((0.5, -1), (0.5, 1), (1.5, -1), (1.5, 1))
ENERGY_WINDOW = (-0.9, 0.9)
CONTOUR_RESOLUTIONS = (32, 64, 128, 256)
FD_GRIDS = (80, 160, 320)


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=4.75)
    reports = []
    for radius in RADII:
        for j, parity in SECTORS:
            contour = argument_principle_study(
                model, j, parity, radius, *ENERGY_WINDOW,
                imaginary_height=0.2,
                contour_resolutions=CONTOUR_RESOLUTIONS,
            )
            exact = scan_energy_levels(
                model, j, parity, radius, *ENERGY_WINDOW,
                samples=401, tolerance=1e-7, strategy="adaptive",
            )
            signed = scan_sign_change_candidates(
                model, j, parity, "energy", *ENERGY_WINDOW,
                radius=radius, samples=801,
            )
            fd = [
                finite_difference_levels(
                    model, j, parity, radius, *ENERGY_WINDOW, n=n,
                )
                for n in FD_GRIDS
            ]

            winding_count = contour["summary"]["estimated_zero_count"]
            exact_energies = [float(row["energy"]) for row in exact["candidates"]]
            signed_energies = [float(row["position"]) for row in signed["candidates"]]
            fd_energies = [[float(value) for value in row["energies"]] for row in fd]
            counts = {
                "argument_principle": winding_count,
                "adaptive_residual_scan": len(exact_energies),
                "signed_crossing_scan": len(signed_energies),
                "finite_difference": [
                    {"n": n, "count": len(values)}
                    for n, values in zip(FD_GRIDS, fd_energies)
                ],
            }
            scalar_counts = [
                counts["argument_principle"],
                counts["adaptive_residual_scan"],
                counts["signed_crossing_scan"],
                *[row["count"] for row in counts["finite_difference"]],
            ]
            if any(value is None for value in scalar_counts):
                raise AssertionError(
                    f"Argument-principle winding did not stabilize at R={radius}, j={j}, P={parity}"
                )
            if len(set(scalar_counts)) != 1:
                raise AssertionError(
                    f"Four-route candidate-count mismatch at R={radius}, j={j}, P={parity}: {counts}"
                )

            matched = []
            for index, exact_energy in enumerate(exact_energies):
                signed_energy = signed_energies[index]
                fd_values = [grid_values[index] for grid_values in fd_energies]
                if abs(exact_energy - signed_energy) > 1e-7:
                    raise AssertionError(
                        f"Exact methods disagree at R={radius}, j={j}, P={parity}, index={index}"
                    )
                fd_difference = fd_values[-1] - exact_energy
                if abs(fd_difference) > 1e-3:
                    raise AssertionError(
                        f"Finest FD level differs by >1e-3 at R={radius}, j={j}, P={parity}"
                    )
                matched.append({
                    "spectral_index": index,
                    "adaptive_exact_energy": exact_energy,
                    "signed_scan_energy": signed_energy,
                    "finite_difference_energies": [
                        {"n": n, "energy": value}
                        for n, value in zip(FD_GRIDS, fd_values)
                    ],
                    "finest_fd_minus_exact": fd_difference,
                })

            reports.append({
                "radius": radius,
                "sector": {"j": j, "parity": parity},
                "counts": counts,
                "all_methods_agree": True,
                "matched_levels": matched,
                "contour_resolution": contour["resolution_results"],
                "contour_summary": contour["summary"],
                "interpretation": (
                    "All four routes returned no levels in the selected energy window."
                    if not matched else
                    "All four routes returned the same count; real-axis exact roots, signed crossings, and FD levels were compared."
                ),
            })

    result = {
        "status": "PASS",
        "date": "2026-12-16",
        "model": model.to_dict(),
        "radii": list(RADII),
        "sectors": [{"j": j, "parity": p} for j, p in SECTORS],
        "energy_window": list(ENERGY_WINDOW),
        "contour_imaginary_height": 0.2,
        "contour_resolutions": list(CONTOUR_RESOLUTIONS),
        "finite_difference_grids": list(FD_GRIDS),
        "report_count": len(reports),
        "reports": reports,
        "scope": (
            "This is a four-route numerical concordance study over 16 "
            "radius/sector combinations at q=19. It is not interval arithmetic, "
            "a certified contour integral, or a proof of complete root counts."
        ),
        "reproduction": "python research_code/verify_argument_principle_sweep.py",
    }
    output = ROOT / "research_data" / "argument_principle_sweep_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": result["status"],
        "model": result["model"],
        "radii": result["radii"],
        "energy_window": result["energy_window"],
        "report_count": result["report_count"],
        "reports": [
            {
                "radius": row["radius"],
                "sector": row["sector"],
                "counts": row["counts"],
                "contour_winding_counts": row["contour_summary"]["winding_counts"],
                "matched_levels": row["matched_levels"],
            }
            for row in reports
        ],
        "scope": result["scope"],
        "reproduction": result["reproduction"],
    }, indent=2))
    return result


if __name__ == "__main__":
    main()
