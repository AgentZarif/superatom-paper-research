#!/usr/bin/env python3
"""Argument-principle winding check for selected q=19 energy windows.

Run from the repository root:
    python research_code/verify_argument_principle_count.py

The contour winding is a finite-resolution numerical estimate, not a
certified eigenvalue count.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti import TIModel, argument_principle_study

ROOT = Path(__file__).resolve().parents[1]
RADIUS = 1.5968885466001494
SECTORS = ((0.5, -1, 1), (0.5, 1, 1), (1.5, -1, 0), (1.5, 1, 0))
RESOLUTIONS = (32, 64, 128, 256)


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=4.75)
    reports = []
    for j, parity, expected in SECTORS:
        report = argument_principle_study(
            model, j, parity, RADIUS, -0.8, 0.8,
            imaginary_height=0.2, contour_resolutions=RESOLUTIONS,
        )
        actual = report["summary"]["estimated_zero_count"]
        if report["status"] != "stable_argument_principle_winding_count":
            raise AssertionError(f"Contour winding did not stabilize for (j={j},P={parity}): {report}")
        if actual != expected:
            raise AssertionError(
                f"Expected winding count {expected} for (j={j},P={parity}), got {actual}"
            )
        reports.append(report)

    result = {
        "status": "PASS",
        "date": "2026-12-16",
        "model": model.to_dict(),
        "radius": RADIUS,
        "energy_rectangle": {
            "real_min": -0.8, "real_max": 0.8,
            "imaginary_min": -0.2, "imaginary_max": 0.2,
        },
        "contour_resolutions": list(RESOLUTIONS),
        "sector_reports": reports,
        "scope": (
            "The argument-principle winding was numerically stable over the "
            "listed contour resolutions for four selected q=19 sectors. "
            "This does not provide a rigorous phase-variation bound or a "
            "certified zero count."
        ),
        "reproduction": "python research_code/verify_argument_principle_count.py",
    }
    output = ROOT / "research_data" / "argument_principle_count_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": result["status"],
        "model": result["model"],
        "radius": result["radius"],
        "energy_rectangle": result["energy_rectangle"],
        "sectors": [
            {
                "sector": row["sector"],
                "status": row["status"],
                "winding_counts": row["summary"]["winding_counts"],
                "estimated_zero_count": row["summary"]["estimated_zero_count"],
                "finest_max_phase_step": row["resolution_results"][-1]["maximum_absolute_phase_step_radians"],
                "minimum_contour_secular_clearance": (
                    row["resolution_results"][-1]["minimum_secular_magnitude"]
                    / row["resolution_results"][-1]["maximum_secular_magnitude"]
                ),
            }
            for row in reports
        ],
        "scope": result["scope"],
        "reproduction": result["reproduction"],
    }, indent=2))
    return result


if __name__ == "__main__":
    main()
