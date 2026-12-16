#!/usr/bin/env python3
"""Adversarial regression for narrow determinant-residual minima.

Run from the repository root:
    python research_code/verify_toolkit_adaptive_scan.py

A five-point legacy scan misses the narrow minimum; the 33-point adaptive
scout grid detects and locally refines it. The function is synthetic and this
test validates scan behavior only, not any physical TI spectrum.
"""
from __future__ import annotations

import json
from pathlib import Path

from superatom_ti.api import _scan_minima, _scan_minima_adaptive

ROOT = Path(__file__).resolve().parents[1]


def main() -> dict:
    center = 0.12345
    width = 1e-4

    def narrow_residual(value: float) -> float:
        delta = value - center
        return delta * delta / (width * width + delta * delta)

    coarse = _scan_minima(narrow_residual, 0.0, 1.0, 5, 1e-6)
    adaptive, diagnostics = _scan_minima_adaptive(
        narrow_residual, 0.0, 1.0, 5, 1e-6, max_samples=33
    )
    if coarse:
        raise AssertionError("The test no longer reproduces the coarse-grid miss")
    if len(adaptive) != 1:
        raise AssertionError(f"Expected one adaptive candidate, got {len(adaptive)}")
    candidate = adaptive[0]
    if abs(candidate["value"] - center) >= 1e-6:
        raise AssertionError("Adaptive minimization did not recover the narrow minimum")
    if candidate["residual"] >= 1e-10:
        raise AssertionError("Adaptive candidate residual is unexpectedly large")
    if diagnostics["scout_grid_samples"] != 33 or diagnostics["is_certified"]:
        raise AssertionError("Adaptive scan diagnostics are incomplete or mislabeled")

    result = {
        "status": "PASS",
        "date": "2026-12-15",
        "test_function": {
            "definition": "(x - center)^2 / (width^2 + (x - center)^2)",
            "center": center,
            "width": width,
            "domain": [0.0, 1.0],
        },
        "coarse_grid": {
            "samples": 5,
            "candidate_count": len(coarse),
            "interpretation": "The fixed grid does not sample the narrow minimum closely enough to register a local minimum.",
        },
        "adaptive_scan": {
            "tolerance": 1e-6,
            "max_samples": 33,
            "candidate": candidate,
            "diagnostics": diagnostics,
        },
        "scope": (
            "Synthetic software regression only. It demonstrates one narrow-well case "
            "missed by a coarse scan and found by a denser adaptive scout grid. It is not "
            "a guarantee that arbitrary roots cannot be missed."
        ),
        "reproduction": "python research_code/verify_toolkit_adaptive_scan.py",
    }
    output = ROOT / "research_data" / "toolkit_adaptive_scan_example.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    main()
