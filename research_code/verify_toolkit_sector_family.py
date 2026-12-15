#!/usr/bin/env python3
"""Reproducible batch comparison across spherical TI angular sectors.

Run from the repository root:
    python research_code/verify_toolkit_sector_family.py

The family run spans two angular momenta and both parities. It retains every
sector's actual status rather than requiring all sectors to have a matched
level in the chosen energy window. A separate narrow-window check verifies
that family-level summaries surface count mismatches.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti import TIModel, compare_sector_family

ROOT = Path(__file__).resolve().parents[1]


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=4.75)
    sectors = ((0.5, -1), (0.5, 1), (1.5, -1), (1.5, 1))
    family = compare_sector_family(
        model, sectors, radius=1.5968885466001494,
        energy_min=-0.8, energy_max=0.8,
        grid_sizes=(80, 160, 320), exact_samples=401,
        exact_residual_tolerance=1e-7, comparison_tolerance=1e-3,
    )
    if family["summary"]["sector_count"] != len(sectors):
        raise AssertionError("The family report omitted a requested sector")
    if len(family["sector_reports"]) != len(sectors):
        raise AssertionError("Per-sector reports are incomplete")
    expected_mismatches = sum(
        report["status"] not in ("matched_by_sorted_spectral_order", "no_levels_in_window")
        for report in family["sector_reports"]
    )
    if family["summary"]["count_mismatch_sector_count"] != expected_mismatches:
        raise AssertionError("The family summary does not tally sector mismatches")
    if family["counts_agree_in_all_sectors"] != (expected_mismatches == 0):
        raise AssertionError("The family status does not reflect per-sector mismatches")

    mismatch_guard = compare_sector_family(
        model, ((0.5, 1),), radius=1.5968885466001494,
        energy_min=-1e-5, energy_max=1e-5,
        grid_sizes=(80, 160), exact_samples=401,
        exact_residual_tolerance=1e-7, comparison_tolerance=1e-3,
    )
    if mismatch_guard["summary"]["count_mismatch_sector_count"] != 1:
        raise AssertionError("The narrow-window count mismatch was not surfaced")
    if mismatch_guard["status"] != "sector_count_mismatch_requires_review":
        raise AssertionError("The family-level mismatch status is incorrect")

    result = {
        "status": "PASS",
        "date": "2026-12-15",
        "model": model.to_dict(),
        "family_benchmark": {
            "sectors_requested": [
                {"j": j, "parity": parity} for j, parity in sectors
            ],
            "radius": family["radius"],
            "energy_window": family["energy_window"],
            "grid_sizes": family["comparison_settings"]["grid_sizes"],
            "summary": family["summary"],
            "sector_results": [
                {
                    "sector": report["sector"],
                    "status": report["status"],
                    "agreement": report["agreement"],
                    "counts": report["counts"],
                    "match_rows": len(report["matches"]),
                }
                for report in family["sector_reports"]
            ],
            "overall_status": family["status"],
        },
        "mismatch_guard": {
            "energy_window": [-1e-5, 1e-5],
            "overall_status": mismatch_guard["status"],
            "mismatch_sector_count": mismatch_guard["summary"]["count_mismatch_sector_count"],
            "sector_status": mismatch_guard["sector_reports"][0]["status"],
            "exact_candidates": mismatch_guard["sector_reports"][0]["counts"]["exact_determinant_candidates"],
            "finite_difference_counts": [
                row["levels"]
                for row in mismatch_guard["sector_reports"][0]["counts"]["finite_difference_by_grid"]
            ],
        },
        "scope": (
            "The benchmark validates family bookkeeping and mismatch propagation for selected "
            "model parameters and sectors. It is not a certified root count, global completeness "
            "proof, material prediction, or physical novelty claim."
        ),
        "reproduction": "python research_code/verify_toolkit_sector_family.py",
    }
    output = ROOT / "research_data" / "toolkit_sector_family_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    main()
