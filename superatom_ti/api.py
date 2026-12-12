"""Validated Python interface for the spherical hard-wall TI solver.

Finite-grid scans return numerical candidates; they are not certified root counts.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import math
from typing import Callable

import numpy as np
from scipy.optimize import minimize_scalar

from . import _exact

__version__ = "0.1.0"


@dataclass(frozen=True)
class TIModel:
    """Continuum model parameters in one consistent unit system (hbar=1)."""
    A: float
    B: float
    M: float

    def __post_init__(self) -> None:
        for name in ("A", "B", "M"):
            value = float(getattr(self, name))
            if not math.isfinite(value) or value <= 0:
                raise ValueError(f"{name} must be a finite positive number")
            object.__setattr__(self, name, value)

    @property
    def q(self) -> float:
        """Dimensionless parameter q=4BM/A^2."""
        return 4.0 * self.B * self.M / self.A**2

    def to_dict(self) -> dict:
        result = asdict(self)
        result["q_4BM_over_A2"] = self.q
        return result


def _sector(j: float, parity: int) -> tuple[int, int]:
    try:
        value = float(j)
    except (TypeError, ValueError) as exc:
        raise ValueError("j must be a positive half-integer") from exc
    if not math.isfinite(value):
        raise ValueError("j must be finite")
    twice = round(2 * value)
    if twice < 1 or twice % 2 != 1 or not math.isclose(2 * value, twice, abs_tol=1e-10, rel_tol=0):
        raise ValueError("j must be a positive half-integer: 0.5, 1.5, 2.5, ...")
    if parity not in (-1, 1):
        raise ValueError("parity must be +1 or -1")
    return int(twice), int(parity)


def determinant_residual(model: TIModel, energy: float, j: float, parity: int, radius: float) -> float:
    """Evaluate the normalized exact hard-wall determinant residual F.

    A value approaching zero indicates a candidate eigenvalue; F is not an
    uncertainty estimate.
    """
    j2, p = _sector(j, parity)
    e, r = float(energy), float(radius)
    if not math.isfinite(e):
        raise ValueError("energy must be finite")
    if not math.isfinite(r) or r <= 0:
        raise ValueError("radius must be finite and positive")
    value = float(_exact.F(e, j2, p, model.M, model.A, model.B, r))
    if not math.isfinite(value):
        raise FloatingPointError("solver returned a non-finite residual")
    return value


def _scan_minima(function: Callable[[float], float], lower: float, upper: float,
                 samples: int, tolerance: float) -> list[dict]:
    if not (math.isfinite(lower) and math.isfinite(upper) and lower < upper):
        raise ValueError("scan bounds must be finite and satisfy lower < upper")
    if not isinstance(samples, int) or not 5 <= samples <= 200_000:
        raise ValueError("samples must be an integer from 5 to 200000")
    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tolerance must be finite and positive")

    grid = np.linspace(lower, upper, samples)
    values = np.asarray([function(float(x)) for x in grid], dtype=float)
    if not np.all(np.isfinite(values)):
        raise FloatingPointError("scan encountered a non-finite residual")

    found: list[dict] = []
    for i in range(1, samples - 1):
        is_minimum = (
            values[i] <= values[i - 1] and values[i] <= values[i + 1]
            and (values[i] < values[i - 1] or values[i] < values[i + 1])
        )
        if not is_minimum:
            continue
        left, right = float(grid[i - 1]), float(grid[i + 1])
        opt = minimize_scalar(
            function, bounds=(left, right), method="bounded",
            options={"xatol": max(1e-13, (right - left) * 1e-12)},
        )
        x, residual = float(opt.x), float(function(float(opt.x)))
        if opt.success and math.isfinite(residual) and residual <= tolerance:
            spacing = max(1e-9 * max(abs(lower), abs(upper), 1), (upper - lower) / samples * 1e-3)
            item = {"value": x, "residual": residual, "bracket": [left, right]}
            if not found or abs(x - found[-1]["value"]) > spacing:
                found.append(item)
            elif residual < found[-1]["residual"]:
                found[-1] = item
    return found


def scan_zero_modes(model: TIModel, j: float, parity: int, radius_min: float,
                    radius_max: float, samples: int = 1200,
                    tolerance: float = 1e-7) -> dict:
    """Scan radius for E=0 candidates using local minima of F.

    The search can miss narrow roots and does not certify completeness.
    """
    j2, p = _sector(j, parity)
    if not math.isfinite(float(radius_min)) or float(radius_min) <= 0:
        raise ValueError("radius_min must be finite and positive")
    candidates = _scan_minima(
        lambda r: determinant_residual(model, 0.0, j2 / 2, p, r),
        float(radius_min), float(radius_max), samples, float(tolerance),
    )
    return {
        "tool": "spherical-ti-toolkit", "tool_version": __version__,
        "status": "candidates_found" if candidates else "no_candidate_within_tolerance",
        "search_type": "finite_grid_local_minimum_non_certified",
        "model": model.to_dict(),
        "sector": {"j": j2 / 2, "parity": p},
        "scan": {"radius_min": float(radius_min), "radius_max": float(radius_max),
                 "samples": samples, "residual_tolerance": float(tolerance)},
        "candidates": [
            {"radius": x["value"], "residual": x["residual"], "grid_bracket": x["bracket"]}
            for x in candidates
        ],
        "warning": "No candidates is not proof of absence; refine the grid and validate roots independently.",
    }


def scan_energy_levels(model: TIModel, j: float, parity: int, radius: float,
                       energy_min: float, energy_max: float, samples: int = 1800,
                       tolerance: float = 1e-7) -> dict:
    """Scan an energy interval for candidate eigenvalues; not a certified count."""
    j2, p = _sector(j, parity)
    r = float(radius)
    if not math.isfinite(r) or r <= 0:
        raise ValueError("radius must be finite and positive")
    candidates = _scan_minima(
        lambda e: determinant_residual(model, e, j2 / 2, p, r),
        float(energy_min), float(energy_max), samples, float(tolerance),
    )
    return {
        "tool": "spherical-ti-toolkit", "tool_version": __version__,
        "status": "candidates_found" if candidates else "no_candidate_within_tolerance",
        "search_type": "finite_grid_local_minimum_non_certified",
        "model": model.to_dict(), "sector": {"j": j2 / 2, "parity": p},
        "radius": r,
        "scan": {"energy_min": float(energy_min), "energy_max": float(energy_max),
                 "samples": samples, "residual_tolerance": float(tolerance)},
        "candidates": [
            {"energy": x["value"], "residual": x["residual"], "grid_bracket": x["bracket"]}
            for x in candidates
        ],
        "warning": "A finite scan can miss or merge levels; compare with a denser scan and an independent discretization.",
    }


def validate_installation() -> dict:
    """Fast smoke tests against selected archived numerical benchmarks."""
    checks = []
    benchmark = TIModel(1.0, 1.0, 4.75)  # q=19
    known = (1.5968885466001494, 1.9496794386208842)
    residuals = [
        determinant_residual(benchmark, 0.0, 0.5, parity, radius)
        for parity in (-1, 1) for radius in known
    ]
    checks.append({
        "name": "known_j_half_zero_mode_radii_both_parities",
        "passed": max(residuals) < 1e-10, "maximum_residual": max(residuals),
    })

    critical = TIModel(1.0, 1.0, 0.25)  # q=1
    values = [
        determinant_residual(critical, 0.0, j, parity, radius)
        for j in (0.5, 1.5, 2.5) for parity in (-1, 1) for radius in (0.7, 1.7, 5.0)
    ]
    checks.append({
        "name": "confluent_repeated_root_finite_and_positive",
        "passed": all(math.isfinite(x) and x > 0 for x in values),
        "cases": len(values), "minimum_residual": min(values), "maximum_residual": max(values),
    })

    errors = []
    for offset in (1e-5, 1e-7, 1e-9):
        for side in (-1.0, 1.0):
            near = TIModel(1.0, 1.0, (1.0 + side * offset) / 4.0)
            errors.append(abs(
                determinant_residual(near, 0.0, 0.5, 1, 1.7)
                - determinant_residual(critical, 0.0, 0.5, 1, 1.7)
            ))
    checks.append({
        "name": "continuity_across_q_equals_one",
        "passed": max(errors) < 1e-4, "maximum_absolute_difference": max(errors),
    })

    scan = scan_zero_modes(benchmark, 0.5, 1, 1.45, 2.10, 401, 1e-7)
    recovered = [x["radius"] for x in scan["candidates"]]
    scan_ok = len(recovered) == 2 and all(
        min(abs(x - target) for x in recovered) < 2e-4 for target in known
    )
    checks.append({
        "name": "zero_mode_scan_recovers_benchmark_pair",
        "passed": scan_ok, "recovered_radii": recovered, "expected_radii": list(known),
    })
    return {
        "tool": "spherical-ti-toolkit", "tool_version": __version__,
        "status": "PASS" if all(x["passed"] for x in checks) else "FAIL",
        "checks": checks,
        "scope": "Smoke tests validate selected software benchmarks, not global spectral completeness.",
    }
