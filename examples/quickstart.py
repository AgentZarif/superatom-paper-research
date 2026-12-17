"""Minimal Python quick start for the Superatom TI Toolkit.

Run after installing the repository with: python -m pip install .
"""
from __future__ import annotations

import json

from superatom_ti import TIModel, determinant_residual, scan_zero_modes


def main() -> None:
    model = TIModel(A=1.0, B=1.0, M=4.75)

    residual = determinant_residual(
        model,
        energy=0.0,
        j=0.5,
        parity=+1,
        radius=1.5968885466001494,
    )
    print(f"Normalized determinant residual: {residual:.6e}")

    report = scan_zero_modes(
        model,
        j=0.5,
        parity=+1,
        radius_min=1.3,
        radius_max=2.2,
        samples=801,
        tolerance=1e-7,
    )
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
