"""Command-line interface for the Superatom TI Toolkit."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .api import (
    TIModel, __version__, argument_principle_study, compare_sector_family, compare_spectra, convergence_study, determinant_residual, scan_zero_mode_family,
    finite_difference_levels, finite_difference_eigensystem, scan_energy_levels, scan_zero_modes, resolution_stability_study, signed_determinant_residual,
    validate_sign_change_bracket, scan_sign_change_candidates,
    validate_installation,
)
from .workflow import execute_config


def _model_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--A", type=float, required=True, help="Dirac coupling A (>0)")
    parser.add_argument("--B", type=float, required=True, help="quadratic coefficient B (>0)")
    parser.add_argument("--M", type=float, required=True, help="mass parameter M (>0)")


def _sector_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--j", type=float, required=True, help="positive half-integer, e.g. 0.5")
    parser.add_argument("--parity", type=int, choices=(-1, 1), required=True)



def _parse_sector_spec(value: str) -> tuple[float, int]:
    """Parse a CLI sector token formatted as J:PARITY, e.g. 0.5:-1."""
    pieces = value.split(":")
    if len(pieces) != 2:
        raise argparse.ArgumentTypeError("sector must use J:PARITY format, e.g. 0.5:+1")
    try:
        return float(pieces[0]), int(pieces[1])
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "sector must use numeric J:PARITY format, e.g. 0.5:+1"
        ) from exc

def _fd_args(parser: argparse.ArgumentParser) -> None:
    _model_args(parser)
    _sector_args(parser)
    parser.add_argument("--radius", type=float, required=True)
    parser.add_argument("--energy-min", type=float, required=True)
    parser.add_argument("--energy-max", type=float, required=True)
    parser.add_argument("--n", type=int, default=240, help="number of interior radial grid points")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="superatom-ti",
        description="Superatom TI Toolkit for the continuum spherical hard-wall topological-insulator model",
    )
    parser.add_argument("--version", action="version", version=f"superatom-ti {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    info = commands.add_parser("info", help="show model scope and numerical limitations")
    info.set_defaults(handler=_info)

    residual = commands.add_parser("residual", help="evaluate the determinant residual at one point")
    _model_args(residual)
    _sector_args(residual)
    residual.add_argument("--energy", type=float, required=True)
    residual.add_argument("--radius", type=float, required=True)
    residual.set_defaults(handler=_residual)

    zeros = commands.add_parser("zero-modes", help="scan radius for E=0 candidates")
    _model_args(zeros)
    _sector_args(zeros)
    zeros.add_argument("--radius-min", type=float, required=True)
    zeros.add_argument("--radius-max", type=float, required=True)
    zeros.add_argument("--samples", type=int, default=1200)
    zeros.add_argument("--tolerance", type=float, default=1e-7)
    zeros.add_argument("--strategy", choices=("adaptive", "grid"), default="adaptive")
    zeros.add_argument("--max-samples", type=int, default=None,
                       help="adaptive scout-grid size; defaults to up to 8x the base samples")
    zeros.set_defaults(handler=_zeros)

    levels = commands.add_parser("spectrum", help="scan determinant residual over an energy interval")
    _model_args(levels)
    _sector_args(levels)
    levels.add_argument("--radius", type=float, required=True)
    levels.add_argument("--energy-min", type=float, required=True)
    levels.add_argument("--energy-max", type=float, required=True)
    levels.add_argument("--samples", type=int, default=1800)
    levels.add_argument("--tolerance", type=float, default=1e-7)
    levels.add_argument("--strategy", choices=("adaptive", "grid"), default="adaptive")
    levels.add_argument("--max-samples", type=int, default=None,
                        help="adaptive scout-grid size; defaults to up to 8x the base samples")
    levels.set_defaults(handler=_levels)

    fd = commands.add_parser("fd-spectrum", help="compute independent finite-difference eigenvalues")
    _fd_args(fd)
    fd.set_defaults(handler=_fd_spectrum)

    fd_states = commands.add_parser(
        "fd-eigensystem",
        help="compute finite-difference eigenvalues and normalized radial spinor components",
    )
    _fd_args(fd_states)
    fd_states.add_argument("--max-states", type=int, default=64,
                           help="maximum number of eigenstates to return (1-512)")
    fd_states.set_defaults(handler=_fd_eigensystem)

    converge = commands.add_parser("converge", help="compare finite-difference spectra across grid sizes")
    _fd_args(converge)
    converge.add_argument("--grids", type=int, nargs="+", default=[80, 160, 320],
                          help="strictly increasing interior point counts")
    converge.set_defaults(handler=_converge)

    compare = commands.add_parser(
        "compare", help="cross-check exact determinant roots against finite-difference spectra"
    )
    _model_args(compare)
    _sector_args(compare)
    compare.add_argument("--radius", type=float, required=True)
    compare.add_argument("--energy-min", type=float, required=True)
    compare.add_argument("--energy-max", type=float, required=True)
    compare.add_argument("--grids", type=int, nargs="+", default=[80, 160, 320])
    compare.add_argument("--exact-samples", type=int, default=2401)
    compare.add_argument("--exact-tolerance", type=float, default=1e-7)
    compare.add_argument("--comparison-tolerance", type=float, default=1e-3,
                         help="absolute energy tolerance used to label agreement")
    compare.add_argument("--exact-strategy", choices=("adaptive", "grid"), default="adaptive")
    compare.add_argument("--exact-max-samples", type=int, default=None)
    compare.set_defaults(handler=_compare)


    compare_family = commands.add_parser(
        "compare-family", help="compare exact and finite-difference spectra across multiple sectors"
    )
    _model_args(compare_family)
    compare_family.add_argument("--sectors", type=_parse_sector_spec, nargs="+", required=True,
                                metavar="J:PARITY",
                                help="one or more sector tokens, e.g. 0.5:+1 1.5:-1")
    compare_family.add_argument("--radius", type=float, required=True)
    compare_family.add_argument("--energy-min", type=float, required=True)
    compare_family.add_argument("--energy-max", type=float, required=True)
    compare_family.add_argument("--grids", type=int, nargs="+", default=[80, 160, 320])
    compare_family.add_argument("--exact-samples", type=int, default=2401)
    compare_family.add_argument("--exact-tolerance", type=float, default=1e-7)
    compare_family.add_argument("--comparison-tolerance", type=float, default=1e-3,
                                help="absolute energy tolerance used to label agreement")
    compare_family.add_argument("--exact-strategy", choices=("adaptive", "grid"), default="adaptive")
    compare_family.add_argument("--exact-max-samples", type=int, default=None)
    compare_family.set_defaults(handler=_compare_family)


    zero_family = commands.add_parser(
        "zero-mode-family", help="scan zero-mode radii across multiple angular-momentum/parity sectors"
    )
    _model_args(zero_family)
    zero_family.add_argument("--sectors", type=_parse_sector_spec, nargs="+", required=True,
                             metavar="J:PARITY",
                             help="one or more sector tokens, e.g. 0.5:+1 1.5:-1")
    zero_family.add_argument("--radius-min", type=float, required=True)
    zero_family.add_argument("--radius-max", type=float, required=True)
    zero_family.add_argument("--samples", type=int, default=1200)
    zero_family.add_argument("--tolerance", type=float, default=1e-7)
    zero_family.add_argument("--strategy", choices=("adaptive", "grid"), default="adaptive")
    zero_family.add_argument("--max-samples", type=int, default=None,
                             help="adaptive scout-grid size; defaults to up to 8x the base samples")
    zero_family.set_defaults(handler=_zero_mode_family)

    stability = commands.add_parser(
        "stability-study", help="check candidate stability across scout-grid budgets"
    )
    _model_args(stability)
    _sector_args(stability)
    stability.add_argument("--scan-variable", choices=("radius", "energy"), required=True)
    stability.add_argument("--lower", type=float, required=True)
    stability.add_argument("--upper", type=float, required=True)
    stability.add_argument("--radius", type=float, default=None,
                           help="required only when --scan-variable energy")
    stability.add_argument("--samples", type=int, default=401)
    stability.add_argument("--sample-budgets", type=int, nargs="+", default=None,
                           help="increasing scout-grid sizes; default: base, 8x, 32x")
    stability.add_argument("--tolerance", type=float, default=1e-7)
    stability.add_argument("--position-tolerance", type=float, default=1e-5)
    stability.set_defaults(handler=_stability_study)

    bracket = commands.add_parser(
        "bracket-check", help="validate and refine a signed determinant sign-change bracket"
    )
    _model_args(bracket)
    _sector_args(bracket)
    bracket.add_argument("--scan-variable", choices=("radius", "energy"), required=True)
    bracket.add_argument("--lower", type=float, required=True)
    bracket.add_argument("--upper", type=float, required=True)
    bracket.add_argument("--radius", type=float, default=None,
                         help="required only when --scan-variable energy")
    bracket.add_argument("--xtol", type=float, default=1e-12)
    bracket.set_defaults(handler=_bracket_check)

    signed_scan = commands.add_parser(
        "signed-scan", help="scan for sampled sign-changing determinant candidates"
    )
    _model_args(signed_scan)
    _sector_args(signed_scan)
    signed_scan.add_argument("--scan-variable", choices=("radius", "energy"), required=True)
    signed_scan.add_argument("--lower", type=float, required=True)
    signed_scan.add_argument("--upper", type=float, required=True)
    signed_scan.add_argument("--radius", type=float, default=None,
                             help="required only when --scan-variable energy")
    signed_scan.add_argument("--samples", type=int, default=801)
    signed_scan.add_argument("--xtol", type=float, default=1e-12)
    signed_scan.set_defaults(handler=_signed_scan)

    contour = commands.add_parser(
        "contour-count", help="estimate energy-root count from a complex secular contour winding"
    )
    _model_args(contour)
    _sector_args(contour)
    contour.add_argument("--radius", type=float, required=True)
    contour.add_argument("--energy-min", type=float, required=True)
    contour.add_argument("--energy-max", type=float, required=True)
    contour.add_argument("--imaginary-height", type=float, default=0.2)
    contour.add_argument("--resolutions", type=int, nargs="+", default=[32, 64, 128, 256])
    contour.set_defaults(handler=_contour_count)

    run_config = commands.add_parser(
        "run-config",
        help="execute a reproducible multi-calculation study from a JSON configuration",
    )
    run_config.add_argument("config", type=Path, help="path to a version-1 study configuration JSON file")
    run_config.add_argument("--output", "-o", type=Path, default=None,
                            help="write the full JSON report to this path")
    run_config.add_argument("--overwrite", action="store_true",
                            help="allow replacing an existing output file")
    run_config.set_defaults(handler=_run_config)

    validate = commands.add_parser("validate", help="run benchmark and repeated-root smoke tests")
    validate.set_defaults(handler=_validate)
    return parser


def _emit(result: dict) -> None:
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))


def _info(args: argparse.Namespace) -> None:
    _emit({
        "tool": "superatom-ti-toolkit", "tool_version": __version__,
        "hamiltonian": "H(k)=(M-B|k|^2) tau_z + A tau_x (sigma dot k), hbar=1",
        "scope": "continuum spherical hard-wall model; positive A, B, M",
        "commands": ["residual", "zero-modes", "spectrum", "fd-spectrum", "fd-eigensystem", "run-config", "converge", "compare", "compare-family", "zero-mode-family", "stability-study", "bracket-check", "signed-scan", "contour-count", "validate"],
        "scan_warning": "zero-modes, spectrum, and stability-study use finite adaptive scout grids; bracket-check is a local sign-change check, not a complete root count",
        "finite_difference_warning": "fd-spectrum, fd-eigensystem, and converge use an independent radial discretization; check grid convergence",
        "model_scope_warning": "This package implements the ideal continuum spherical hard-wall TI model only; it is not a general material or boundary-condition simulator.",
    })


def _residual(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    value = determinant_residual(model, args.energy, args.j, args.parity, args.radius)
    _emit({
        "tool": "superatom-ti-toolkit", "tool_version": __version__,
        "model": model.to_dict(),
        "point": {"energy": args.energy, "j": args.j, "parity": args.parity, "radius": args.radius},
        "normalized_determinant_residual": value,
        "interpretation": "Values approaching zero indicate a hard-wall eigenvalue; this is not an uncertainty estimate.",
    })


def _zeros(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(scan_zero_modes(
        model, args.j, args.parity, args.radius_min, args.radius_max,
        args.samples, args.tolerance, strategy=args.strategy, max_samples=args.max_samples,
    ))


def _levels(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(scan_energy_levels(
        model, args.j, args.parity, args.radius, args.energy_min, args.energy_max,
        args.samples, args.tolerance, strategy=args.strategy, max_samples=args.max_samples,
    ))


def _fd_spectrum(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(finite_difference_levels(
        model, args.j, args.parity, args.radius, args.energy_min, args.energy_max, args.n,
    ))


def _fd_eigensystem(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(finite_difference_eigensystem(
        model, args.j, args.parity, args.radius,
        args.energy_min, args.energy_max, n=args.n, max_states=args.max_states,
    ))


def _converge(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(convergence_study(
        model, args.j, args.parity, args.radius, args.energy_min, args.energy_max,
        tuple(args.grids),
    ))



def _compare(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(compare_spectra(
        model, args.j, args.parity, args.radius, args.energy_min, args.energy_max,
        grid_sizes=tuple(args.grids), exact_samples=args.exact_samples,
        exact_residual_tolerance=args.exact_tolerance,
        comparison_tolerance=args.comparison_tolerance,
        exact_strategy=args.exact_strategy, exact_max_samples=args.exact_max_samples,
    ))




def _zero_mode_family(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(scan_zero_mode_family(
        model, tuple(args.sectors), args.radius_min, args.radius_max,
        samples=args.samples, tolerance=args.tolerance,
        strategy=args.strategy, max_samples=args.max_samples,
    ))

def _compare_family(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(compare_sector_family(
        model, tuple(args.sectors), args.radius, args.energy_min, args.energy_max,
        grid_sizes=tuple(args.grids), exact_samples=args.exact_samples,
        exact_residual_tolerance=args.exact_tolerance,
        comparison_tolerance=args.comparison_tolerance,
        exact_strategy=args.exact_strategy, exact_max_samples=args.exact_max_samples,
    ))

def _stability_study(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(resolution_stability_study(
        model, args.j, args.parity, args.scan_variable, args.lower, args.upper,
        radius=args.radius, samples=args.samples,
        sample_budgets=tuple(args.sample_budgets) if args.sample_budgets else None,
        residual_tolerance=args.tolerance,
        position_tolerance=args.position_tolerance,
    ))


def _bracket_check(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(validate_sign_change_bracket(
        model, args.j, args.parity, args.scan_variable,
        args.lower, args.upper, radius=args.radius, xtol=args.xtol,
    ))


def _signed_scan(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(scan_sign_change_candidates(
        model, args.j, args.parity, args.scan_variable,
        args.lower, args.upper, radius=args.radius,
        samples=args.samples, xtol=args.xtol,
    ))


def _contour_count(args: argparse.Namespace) -> None:
    model = TIModel(args.A, args.B, args.M)
    _emit(argument_principle_study(
        model, args.j, args.parity, args.radius,
        args.energy_min, args.energy_max,
        imaginary_height=args.imaginary_height,
        contour_resolutions=tuple(args.resolutions),
    ))


def _run_config(args: argparse.Namespace) -> None:
    try:
        with args.config.open("r", encoding="utf-8") as stream:
            configuration = json.load(stream)
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"configuration file {str(args.config)!r} is not valid JSON "
            f"(line {exc.lineno}, column {exc.colno}): {exc.msg}"
        ) from exc

    report = execute_config(configuration)
    serialized = json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n"
    if args.output is None:
        print(serialized, end="")
        return
    if args.output.resolve() == args.config.resolve():
        raise ValueError("output path must differ from the input configuration path")
    if args.output.exists() and not args.overwrite:
        raise ValueError(
            f"output file {str(args.output)!r} already exists; pass --overwrite to replace it"
        )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_name(args.output.name + ".tmp")
    temporary.write_text(serialized, encoding="utf-8")
    temporary.replace(args.output)
    _emit({
        "status": "report_written",
        "output": str(args.output),
        "config_sha256": report["provenance"]["config_sha256"],
        "calculation_count": len(report["calculations"]),
    })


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
    except (ValueError, FloatingPointError, OverflowError, OSError) as exc:
        print(json.dumps({"status": "ERROR", "message": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
