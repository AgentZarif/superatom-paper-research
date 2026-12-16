#!/usr/bin/env python3
"""Reproducible finite-grid signed determinant crossing scan for q=19.

Run from the repository root:
    python research_code/verify_toolkit_signed_scan.py

The results are sampled crossing candidates, not a complete root count.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti import TIModel, scan_sign_change_candidates

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_RADII = (1.5968885466001494, 1.9496794386208842)


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=4.75)
    radius_scan = scan_sign_change_candidates(
        model, 0.5, 1, "radius", 1.45, 2.10, samples=801,
    )
    if radius_scan["summary"]["candidate_count"] != 2:
        raise AssertionError(f"Expected two sampled radius crossings: {radius_scan}")
    for candidate, expected in zip(radius_scan["candidates"], EXPECTED_RADII):
        if abs(candidate["position"] - expected) >= 1e-9:
            raise AssertionError(
                f"Signed scan root {candidate['position']:.14g} != {expected:.14g}"
            )
        if candidate["residual"] >= 1e-10:
            raise AssertionError("Radius crossing residual exceeded benchmark limit")

    energy_scan = scan_sign_change_candidates(
        model, 0.5, 1, "energy", -0.1, 0.1,
        radius=1.5968885466001494, samples=401,
    )
    if energy_scan["summary"]["candidate_count"] != 1:
        raise AssertionError(f"Expected one sampled energy crossing: {energy_scan}")
    if abs(energy_scan["candidates"][0]["position"]) >= 1e-9:
        raise AssertionError("Energy crossing did not reproduce E=0")
    if energy_scan["candidates"][0]["residual"] >= 1e-10:
        raise AssertionError("Energy crossing residual exceeded benchmark limit")

    empty_guard = scan_sign_change_candidates(
        model, 0.5, 1, "radius", 1.7, 1.8, samples=101,
    )
    if empty_guard["summary"]["candidate_count"] != 0:
        raise AssertionError("The non-crossing control interval returned a candidate")

    result = {
        "status": "PASS",
        "date": "2026-12-15",
        "model": model.to_dict(),
        "radius_scan": radius_scan,
        "energy_scan": energy_scan,
        "no_crossing_control": empty_guard,
        "scope": (
            "The benchmark checks recovery of two selected radius crossings "
            "and one energy crossing, plus an empty control interval. The "
            "finite-grid sign-change scan does not establish a complete root count."
        ),
        "reproduction": "python research_code/verify_toolkit_signed_scan.py",
    }
    output = ROOT / "research_data" / "toolkit_signed_scan_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    main()
