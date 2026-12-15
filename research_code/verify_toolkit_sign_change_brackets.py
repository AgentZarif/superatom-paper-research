#!/usr/bin/env python3
"""Reproducible sign-change validation of selected q=19 TI determinant roots.

Run from the repository root:
    python research_code/verify_toolkit_sign_change_brackets.py

The benchmark validates selected local brackets on the complex-conjugate
bulk-root branch. It does not count every root in a scan interval.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti import TIModel, validate_sign_change_bracket

ROOT = Path(__file__).resolve().parents[1]


def main() -> dict:
    model = TIModel(A=1.0, B=1.0, M=4.75)
    radius_brackets = (
        (1.596, 1.598, 1.5968885466001494),
        (1.949, 1.951, 1.9496794386208842),
    )
    radius_checks = [
        validate_sign_change_bracket(
            model, 0.5, 1, "radius", lower, upper,
        )
        for lower, upper, _ in radius_brackets
    ]
    for result, (_, _, expected) in zip(radius_checks, radius_brackets):
        if result["status"] != "sign_change_bracket_validated":
            raise AssertionError(f"Radius bracket was not validated: {result}")
        if abs(result["root"] - expected) >= 1e-9:
            raise AssertionError(
                f"Bracket root {result['root']:.14g} does not match {expected:.14g}"
            )
        if result["root_residual"] >= 1e-10:
            raise AssertionError("Refined radius root residual exceeded the benchmark limit")

    energy_check = validate_sign_change_bracket(
        model, 0.5, 1, "energy", -0.1, 0.1,
        radius=1.5968885466001494,
    )
    if energy_check["status"] != "sign_change_bracket_validated":
        raise AssertionError(f"Energy bracket was not validated: {energy_check}")
    if abs(energy_check["root"]) >= 1e-9 or energy_check["root_residual"] >= 1e-10:
        raise AssertionError("Energy bracket did not reproduce the zero-energy level")

    no_sign_change_guard = validate_sign_change_bracket(
        model, 0.5, 1, "radius", 1.7, 1.8,
    )
    if no_sign_change_guard["status"] != "no_sign_change_detected":
        raise AssertionError("Expected a non-crossing interval to remain unvalidated")
    if no_sign_change_guard["root"] is not None:
        raise AssertionError("A root was fabricated without a sign change")

    result = {
        "status": "PASS",
        "date": "2026-12-15",
        "model": model.to_dict(),
        "radius_bracket_checks": radius_checks,
        "energy_bracket_check": energy_check,
        "no_sign_change_guard": no_sign_change_guard,
        "scope": (
            "The benchmark checks three selected sign-changing root brackets "
            "on the complex-conjugate bulk-root branch and one non-crossing "
            "interval. It is not interval arithmetic or a complete root count."
        ),
        "reproduction": "python research_code/verify_toolkit_sign_change_brackets.py",
    }
    output = ROOT / "research_data" / "toolkit_sign_change_bracket_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    main()
