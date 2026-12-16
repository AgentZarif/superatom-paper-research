#!/usr/bin/env python3
"""Reproducible exact-versus-finite-difference spectral comparison.

Run from the repository root:
    python research_code/verify_toolkit_spectral_comparison.py

The script checks both a successful matched benchmark and a deliberately
narrow window where finite-grid and exact candidate counts differ. The second
case verifies that the tool reports a mismatch rather than fabricating a
one-to-one spectral assignment.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti import TIModel, compare_spectra

ROOT = Path(__file__).resolve().parents[1]


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=4.75)
    matched = compare_spectra(
        model, j=0.5, parity=1, radius=1.5968885466001494,
        energy_min=-0.3, energy_max=0.3,
        grid_sizes=(80, 160, 320), exact_samples=401,
        exact_residual_tolerance=1e-7, comparison_tolerance=1e-3,
    )
    if matched["status"] != "matched_by_sorted_spectral_order":
        raise AssertionError(f"Expected complete match, got {matched['status']}")
    if matched["agreement"] != "agreement_within_tolerance":
        raise AssertionError(f"Expected agreement, got {matched['agreement']}")
    if matched["counts"]["exact_determinant_candidates"] != 1:
        raise AssertionError("Expected one exact determinant candidate")
    if [x["levels"] for x in matched["counts"]["finite_difference_by_grid"]] != [1, 1, 1]:
        raise AssertionError("Expected one FD eigenvalue on every grid")

    mismatch = compare_spectra(
        model, j=0.5, parity=1, radius=1.5968885466001494,
        energy_min=-1e-5, energy_max=1e-5,
        grid_sizes=(80, 160), exact_samples=401,
        exact_residual_tolerance=1e-7, comparison_tolerance=1e-3,
    )
    if mismatch["status"] != "exact_fd_level_count_mismatch":
        raise AssertionError(f"Mismatch was not exposed: {mismatch['status']}")
    if mismatch["agreement"] != "level_counts_do_not_match":
        raise AssertionError("Count mismatch did not propagate to the agreement label")

    row = matched["matches"][0]
    result = {
        "status": "PASS",
        "benchmark": {
            "model": model.to_dict(),
            "sector": matched["sector"],
            "radius": matched["radius"],
            "energy_window": matched["energy_window"],
            "exact_candidate_count": matched["counts"]["exact_determinant_candidates"],
            "finite_difference_counts": [
                x["levels"] for x in matched["counts"]["finite_difference_by_grid"]
            ],
            "exact_energy": row["exact_energy"],
            "finite_difference_energies_by_grid": row["finite_difference_energies_by_grid"],
            "richardson_estimate": row["richardson_estimate_assuming_second_order"],
            "absolute_richardson_difference": row["absolute_richardson_difference"],
            "exact_determinant_residual": row["exact_determinant_residual"],
            "agreement": matched["agreement"],
        },
        "mismatch_guard": {
            "status": mismatch["status"],
            "exact_candidate_count": mismatch["counts"]["exact_determinant_candidates"],
            "finite_difference_counts": [
                x["levels"] for x in mismatch["counts"]["finite_difference_by_grid"]
            ],
            "agreement": mismatch["agreement"],
        },
        "scope": (
            "This benchmark validates numerical matching and mismatch reporting for "
            "one sector and model. It is not a global completeness proof or a physical "
            "novelty claim. Exact scanning can miss roots and FD values require grid checks."
        ),
        "reproduction": "python research_code/verify_toolkit_spectral_comparison.py",
    }
    output = ROOT / "research_data" / "toolkit_spectral_comparison_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    main()
