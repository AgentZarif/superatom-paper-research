#!/usr/bin/env python3
"""Reproducible resolution-stability study for q=19 determinant candidates.

Run from the repository root:
    python research_code/verify_toolkit_resolution_stability.py

This checks persistence across selected finite scout-grid budgets; it is not
a root-counting or completeness proof.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti import TIModel, resolution_stability_study

ROOT = Path(__file__).resolve().parents[1]
RADIUS_ROOT = 1.5968885466001494


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=4.75)
    radius_study = resolution_stability_study(
        model, 0.5, 1, "radius", 1.45, 2.10,
        samples=401, sample_budgets=(401, 1601, 3201),
        residual_tolerance=1e-7, position_tolerance=1e-5,
    )
    energy_study = resolution_stability_study(
        model, 0.5, 1, "energy", -0.1, 0.1,
        radius=RADIUS_ROOT, samples=401, sample_budgets=(401, 1601),
        residual_tolerance=1e-7, position_tolerance=1e-5,
    )

    if radius_study["status"] != "stable_under_refinement":
        raise AssertionError(f"Radius study was not stable: {radius_study['status']}")
    if radius_study["summary"]["candidate_counts"] != [2, 2, 2]:
        raise AssertionError("Expected two zero-mode radii at all three budgets")
    if energy_study["status"] != "stable_under_refinement":
        raise AssertionError(f"Energy study was not stable: {energy_study['status']}")
    if energy_study["summary"]["candidate_counts"] != [1, 1]:
        raise AssertionError("Expected one energy candidate at both budgets")
    energy_candidate = energy_study["resolution_runs"][-1]["candidates"][0]["value"]
    if abs(energy_candidate) >= 1e-5:
        raise AssertionError(f"Energy candidate {energy_candidate} did not reproduce E=0")

    result = {
        "status": "PASS",
        "date": "2026-12-15",
        "model": model.to_dict(),
        "radius_study": radius_study,
        "energy_study": energy_study,
        "scope": (
            "The benchmark checks persistence of selected q=19 determinant "
            "candidates across the listed finite scout-grid budgets. It does "
            "not certify root counts or exclude roots missed at every budget."
        ),
        "reproduction": "python research_code/verify_toolkit_resolution_stability.py",
    }
    output = ROOT / "research_data" / "toolkit_resolution_stability_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    main()
