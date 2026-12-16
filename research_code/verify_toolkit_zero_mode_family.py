#!/usr/bin/env python3
"""Reproducible batch zero-mode radius scan across angular sectors.

Run from the repository root:
    python research_code/verify_toolkit_zero_mode_family.py

The q=19 model reproduces the known j=1/2 pair in both parities over the
selected radius interval. The j=3/2 scans are expected to return no candidates
in that same interval for these parameters. A no-candidate scan is not a
completeness proof.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti import TIModel, scan_zero_mode_family

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = (1.5968885466001494, 1.9496794386208842)


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=4.75)
    sectors = ((0.5, -1), (0.5, 1), (1.5, -1), (1.5, 1))
    family = scan_zero_mode_family(
        model, sectors, radius_min=1.45, radius_max=2.10,
        samples=401, tolerance=1e-7,
    )
    if family["status"] != "candidates_found_in_some_sectors":
        raise AssertionError(f"Unexpected family status: {family['status']}")
    if family["summary"]["sector_count"] != 4:
        raise AssertionError("The report omitted one or more requested sectors")
    if family["summary"]["sectors_with_candidates"] != 2:
        raise AssertionError("Expected both j=1/2 parity sectors to contain candidates")
    if family["summary"]["sectors_without_candidates"] != 2:
        raise AssertionError("Expected no candidates in the two j=3/2 scans")
    if family["summary"]["candidate_count_total"] != 4:
        raise AssertionError("Expected four candidates in total")
    for report in family["sector_results"][:2]:
        if report["candidate_count"] != 2:
            raise AssertionError(f"Expected two candidates in {report['sector']}")
        actual = [row["radius"] for row in report["candidates"]]
        for radius, expected in zip(actual, EXPECTED):
            if abs(radius - expected) >= 2e-4:
                raise AssertionError(
                    f"Radius {radius:.12g} does not reproduce benchmark {expected:.12g}"
                )
    if [row["candidate_count"] for row in family["sector_results"][2:]] != [0, 0]:
        raise AssertionError("The j=3/2 sector scans unexpectedly returned candidates")

    result = {
        "status": "PASS",
        "date": "2026-12-15",
        "model": model.to_dict(),
        "scan": family["scan"],
        "summary": family["summary"],
        "sector_results": family["sector_results"],
        "scope": (
            "This benchmark checks recovery of selected j=1/2 zero-mode radii and "
            "family-level no-candidate reporting in selected j=3/2 radius scans. "
            "It is not a certified root count or proof of absence."
        ),
        "reproduction": "python research_code/verify_toolkit_zero_mode_family.py",
    }
    output = ROOT / "research_data" / "toolkit_zero_mode_family_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    main()
