#!/usr/bin/env python3
"""Validate and summarize a Superatom zero-mode audit JSON file.

This is an archive-audit utility, not a solver and not scientific validation.
It checks arithmetic consistency, determinant residuals, and reported
finite-difference convergence without changing the source research data.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

DEFAULT_INPUT = Path(__file__).resolve().parents[1] / "research_data" / "zero_mode_crossing_audit.json"


def _finite_number(value: Any, label: str, errors: list[str]) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        errors.append(f"{label}: expected a finite number")
        return None
    return float(value)


def audit(data: dict[str, Any], tolerance: float = 1e-8) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(data, dict):
        return {"valid": False, "errors": ["top-level JSON value must be an object"], "warnings": []}

    params = data.get("dimensionless_parameters")
    roots = data.get("analytic_j_half_roots")
    checks = data.get("archived_exact_determinant_checks")
    rows = data.get("finite_difference_convergence")
    if not all(isinstance(x, dict) for x in (params, roots)):
        return {"valid": False, "errors": ["missing or malformed parameters/root sections"], "warnings": []}
    if not isinstance(checks, list) or not isinstance(rows, list) or not rows:
        return {"valid": False, "errors": ["determinant checks and non-empty convergence rows are required"], "warnings": []}

    A = _finite_number(params.get("A"), "A", errors)
    B = _finite_number(params.get("B"), "B", errors)
    M = _finite_number(params.get("M"), "M", errors)
    q = _finite_number(params.get("q_4BM_over_A2"), "q_4BM_over_A2", errors)
    R0 = _finite_number(params.get("R0"), "R0", errors)
    if None not in (A, B, M, q, R0) and A != 0 and R0 != 0:
        expected_q = 4 * B * M / (A * A)
        expected_R0 = A / M if M != 0 else math.nan
        if abs(q - expected_q) > tolerance * max(1.0, abs(expected_q)):
            errors.append(f"q mismatch: stored {q:.12g}, calculated {expected_q:.12g}")
        if not math.isfinite(expected_R0) or abs(R0 - expected_R0) > tolerance * max(1.0, abs(expected_R0)):
            errors.append(f"R0 mismatch: stored {R0:.12g}, calculated {expected_R0:.12g}")

    radii = roots.get("R")
    ratios = roots.get("R_over_R0")
    if not isinstance(radii, list) or not isinstance(ratios, list) or len(radii) != len(ratios) or not radii:
        errors.append("analytic root radii and normalized radii must be non-empty lists of equal length")
        radii, ratios = [], []
    else:
        for i, (radius, ratio) in enumerate(zip(radii, ratios)):
            r = _finite_number(radius, f"analytic R[{i}]", errors)
            rr = _finite_number(ratio, f"analytic R/R0[{i}]", errors)
            if r is not None and rr is not None and R0 not in (None, 0):
                if abs(r / R0 - rr) > tolerance * max(1.0, abs(rr)):
                    errors.append(f"analytic root {i}: R/R0 does not match R divided by R0")

    determinant_residuals = []
    for i, item in enumerate(checks):
        if not isinstance(item, dict):
            errors.append(f"determinant check {i}: expected an object")
            continue
        residual = _finite_number(item.get("normalized_determinant"), f"determinant residual {i}", errors)
        if residual is not None:
            determinant_residuals.append(abs(residual))
            if abs(residual) > tolerance:
                warnings.append(f"determinant check {i} residual {abs(residual):.3g} exceeds tolerance {tolerance:g}")

    convergence = []
    previous_n = -1
    previous_errors = None
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            errors.append(f"convergence row {i}: expected an object")
            continue
        n = row.get("n_radial_points")
        rr = row.get("R_roots")
        ee = row.get("absolute_error_vs_exact")
        if isinstance(n, bool) or not isinstance(n, int) or n <= previous_n:
            errors.append(f"convergence row {i}: n_radial_points must be strictly increasing positive integers")
        else:
            previous_n = n
        if not isinstance(rr, list) or not isinstance(ee, list) or len(rr) != len(radii) or len(ee) != len(radii):
            errors.append(f"convergence row {i}: R_roots and absolute_error_vs_exact must match analytic root count")
            continue
        computed = []
        for j, (r_fd, reported_error, r_exact) in enumerate(zip(rr, ee, radii)):
            rf = _finite_number(r_fd, f"row {i} R_roots[{j}]", errors)
            re = _finite_number(reported_error, f"row {i} error[{j}]", errors)
            rx = _finite_number(r_exact, f"analytic R[{j}]", errors)
            if None not in (rf, re, rx):
                actual = abs(rf - rx)
                computed.append(actual)
                if abs(actual - re) > max(tolerance, tolerance * actual):
                    errors.append(f"row {i} root {j}: reported absolute error does not match |R_fd - R_exact|")
        if len(computed) == len(radii):
            if previous_errors is not None and any(now >= old for now, old in zip(computed, previous_errors)):
                warnings.append(f"finite-difference error is not strictly decreasing at n={n}")
            previous_errors = computed
            convergence.append({"n_radial_points": n, "absolute_errors": computed})

    tangency = data.get("first_lobe_tangency", {})
    scope = tangency.get("scope", "") if isinstance(tangency, dict) else ""
    if "global root-count theorem not established" in str(scope):
        warnings.append("tangency is local/numerical; do not describe it as a global root-count theorem")
    status = str(data.get("status", ""))
    if "not a novelty claim" in status:
        warnings.append("reproduction status is not a novelty or priority assessment")
    if not data.get("caveats"):
        warnings.append("no caveats are recorded")

    return {
        "valid": not errors,
        "errors": errors,
        "warnings": warnings,
        "summary": {
            "analytic_roots": len(radii),
            "determinant_checks": len(determinant_residuals),
            "max_abs_determinant_residual": max(determinant_residuals, default=None),
            "convergence_rows": convergence,
            "smallest_reported_grid_error": min(
                (e for row in convergence for e in row["absolute_errors"]), default=None
            ),
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=DEFAULT_INPUT, help="audit JSON (default: repository audit)")
    parser.add_argument("--tolerance", type=float, default=1e-8, help="absolute/relative consistency tolerance")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args(argv)
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"cannot read audit: {exc}", file=sys.stderr)
        return 2
    result = audit(data, args.tolerance)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Superatom zero-mode audit")
        print("=========================")
        print("CONSISTENT" if result["valid"] else "INVALID")
        for key, value in result.get("summary", {}).items():
            print(f"{key}: {value}")
        for item in result["warnings"]:
            print(f"WARNING: {item}")
        for item in result["errors"]:
            print(f"ERROR: {item}")
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
