"""Optional Matplotlib example for inspecting one finite-difference state.

Install Matplotlib separately if needed:
    python -m pip install matplotlib

Run from the repository root after installing Superatom:
    python examples/plot_radial_state.py
"""
from __future__ import annotations

import sys

from superatom_ti import TIModel, finite_difference_eigensystem


def main() -> int:
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("This optional example needs Matplotlib: python -m pip install matplotlib", file=sys.stderr)
        return 2

    model = TIModel(A=1.0, B=1.0, M=4.75)
    report = finite_difference_eigensystem(
        model,
        j=0.5,
        parity=1,
        radius=1.5968885466001494,
        energy_min=-0.3,
        energy_max=0.3,
        n=160,
        max_states=8,
    )
    if not report["states"]:
        print("No finite-difference states were found in the selected energy window.")
        return 1

    state = report["states"][0]
    radius = report["radial_grid"]
    plt.plot(radius, state["component_a"], label="component a")
    plt.plot(radius, state["component_b"], label="component b")
    plt.xlabel("Radius")
    plt.ylabel("Normalized radial component")
    plt.title(f"j={report['sector']['j']}, parity={report['sector']['parity']}, E={state['energy']:.6g}")
    plt.legend()
    plt.tight_layout()
    plt.show()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
