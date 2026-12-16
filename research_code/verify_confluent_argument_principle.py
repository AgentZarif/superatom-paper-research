#!/usr/bin/env python3
"""Argument-principle contour test through the q=1 confluent point.

Run from the repository root:
    python research_code/verify_confluent_argument_principle.py

The zero-energy bulk roots coincide at q=1, but the divided-difference
secular function has a finite confluent continuation. The contour winding
should remain stable in a small energy rectangle containing E=0.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti import TIModel, argument_principle_study

ROOT = Path(__file__).resolve().parents[1]


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=0.25)
    reports = []
    for j, parity in ((0.5, -1), (0.5, 1), (1.5, -1), (1.5, 1)):
        report = argument_principle_study(
            model, j, parity, 1.5, -0.1, 0.1,
            imaginary_height=0.05,
            contour_resolutions=(32, 64, 128, 256),
        )
        if report["status"] != "stable_argument_principle_winding_count":
            raise AssertionError(f"Unstable q=1 winding in sector {(j, parity)}: {report}")
        if report["summary"]["estimated_zero_count"] != 0:
            raise AssertionError(
                f"Unexpected q=1 zero in selected small window for sector {(j, parity)}"
            )
        reports.append(report)

    result = {
        "status": "PASS",
        "date": "2026-12-16",
        "model": model.to_dict(),
        "radius": 1.5,
        "energy_rectangle": {
            "real_min": -0.1, "real_max": 0.1,
            "imaginary_min": -0.05, "imaginary_max": 0.05,
        },
        "sectors": reports,
        "scope": (
            "The q=1 argument-principle winding remained stable across four "
            "contour resolutions while the rectangle contained the repeated "
            "bulk-root point E=0. This is a numerical test of the confluent "
            "continuation, not a new proof of the analytic no-zero theorem."
        ),
        "reproduction": "python research_code/verify_confluent_argument_principle.py",
    }
    output = ROOT / "research_data" / "confluent_argument_principle_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": result["status"],
        "model": result["model"],
        "radius": result["radius"],
        "energy_rectangle": result["energy_rectangle"],
        "sectors": [
            {
                "sector": row["sector"],
                "winding_counts": row["summary"]["winding_counts"],
                "estimated_zero_count": row["summary"]["estimated_zero_count"],
                "max_phase_step": row["resolution_results"][-1]["maximum_absolute_phase_step_radians"],
            }
            for row in reports
        ],
        "scope": result["scope"],
        "reproduction": result["reproduction"],
    }, indent=2))
    return result


if __name__ == "__main__":
    main()
