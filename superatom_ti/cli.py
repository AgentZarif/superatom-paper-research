"""Command-line interface for the Spherical TI Toolkit."""
from __future__ import annotations

import argparse
import json
import sys

from .api import (
    TIModel, __version__, determinant_residual, scan_energy_levels,
    scan_zero_modes, validate_installation,
)


def _model_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--A", type=float, required=True, help="Dirac coupling A (>0)")
    parser.add_argument("--B", type=float, required=True, help="quadratic coefficient B (>0)")
    parser.add_argument("--M", type=float, required=True, help="mass parameter M (>0)")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="spherical-ti",
        description="Numerical hard-wall spherical topological-insulator toolkit",
    )
    parser.add_argument("--version", action="version", version=f"spherical-ti {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    info = commands.add_parser("info", help="show model scope and numerical limitations")
    info.set_defaults(handler=_info)

    residual = commands.add_parser("residual", help="evaluate the determinant residual at one point")
    _model_args(residual)
    residual.add_argument("--energy", type=float, required=True)
    residual.add_argument("--j", type=float, required=True, help="positive half-integer, e.g. 0.5")
    residual.add_argument("--parity", type=int, choices=(-1, 1), required=True)
    residual.add_argument("--radius", type=float, required=True)
    residual.set_defaults(handler=_residual)

    zeros = commands.add_parser("zero-modes", help="scan radius for E=0 candidates")
    _model_args(zeros)
    zeros.add_argument("--j", type=float, required=True)
    zeros.add_argument("--parity", type=int, choices=(-1, 1), required=True)
    zeros.add_argument("--radius-min", type=float, required=True)
    zeros.add_argument("--radius-max", type=float, required=True)
    zeros.add_argument("--samples", type=int, default=1200)
    zeros.add_argument("--tolerance", type=float, default=1e-7)
    zeros.set_defaults(handler=_zeros)

    levels = commands.add_parser("spectrum", help="scan an energy interval for candidate levels")
    _model_args(levels)
    levels.add_argument("--j", type=float, required=True)
    levels.add_argument("--parity", type=int, choices=(-1, 1), required=True)
    levels.add_argument("--radius", type=float, required=True)
    levels.add_argument("--energy-min", type=float, required=True)
    levels.add_argument("--energy-max", type=float, required=True)
    levels.add_argument("--samples", type=int, default=1800)
    levels.add_argument("--tolerance", type=float, default=1e-7)
    levels.set_defaults(handler=_levels)

    validate = commands.add_parser("validate", help="run benchmark and repeated-root smoke tests")
    validate.set_defaults(handler=_validate)
    return parser


def _emit(result: dict) -> None:
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))


def _info(args: argparse.Namespace) -> None:
    _emit({
        "tool": "spherical-ti-toolkit", "tool_version": __version__,
        "hamiltonian": "H(k)=(M-B|k|^2) tau_z + A tau_x (sigma dot k), hbar=1",
        "scope": "continuum spherical hard-wall model; positive A, B, M",
        "commands": ["residual", "zero-modes", "spectrum", "validate"],
        "scan_warning": "zero-modes and spectrum use finite-grid local-minimum searches; neither certifies a complete root count",
        "prior_art_warning": "The arbitrary-j spherical hard-wall spectrum is known in the literature; reproducing it is not by itself a novelty claim.",
    })


def _residual(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    value = determinant_residual(model, args.energy, args.j, args.parity, args.radius)
    _emit({
        "tool": "spherical-ti-toolkit", "tool_version": __version__,
        "model": model.to_dict(),
        "point": {"energy": args.energy, "j": args.j, "parity": args.parity, "radius": args.radius},
        "normalized_determinant_residual": value,
        "interpretation": "Values approaching zero indicate a hard-wall eigenvalue; this is not an uncertainty estimate.",
    })


def _zeros(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(scan_zero_modes(
        model, args.j, args.parity, args.radius_min, args.radius_max,
        args.samples, args.tolerance,
    ))


def _levels(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(scan_energy_levels(
        model, args.j, args.parity, args.radius, args.energy_min, args.energy_max,
        args.samples, args.tolerance,
    ))


def _validate(args: argparse.Namespace) -> None:
    result = validate_installation()
    _emit(result)
    if result["status"] != "PASS":
        raise SystemExit(1)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        args.handler(args)
        return 0
    except (ValueError, FloatingPointError, OverflowError) as exc:
        print(json.dumps({"status": "ERROR", "message": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
