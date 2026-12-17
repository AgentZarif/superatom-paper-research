# Superatom TI Toolkit

**Superatom TI Toolkit** is an installable Python package and command-line application for numerical calculations in the continuum spherical hard-wall topological-insulator (TI) model.

It is designed to be used as a tool: run calculations from the terminal, call the same numerical routines from Python, and exchange machine-readable JSON results with other software.

> **Model scope:** the maintained package implements the continuum spherical hard-wall TI model. The historical spherical-jellium/SOC research archive in this repository is a different physical model and is not implemented by this toolkit.

## Install

Python 3.10 or newer is required. From a clone of this repository:

```bash
git clone https://github.com/AgentZarif/superatom-paper-research.git
cd superatom-paper-research
python -m pip install .
```

Check the installation:

```bash
superatom-ti --version
superatom-ti info
superatom-ti validate
```

The previous `spherical-ti` command remains available as a backwards-compatible alias.

For development, install an editable copy instead:

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

## First calculation

Evaluate the normalized determinant residual at a specified energy, angular-momentum sector, and radius:

```bash
superatom-ti residual --A 1 --B 1 --M 4.75 \
  --energy 0 --j 0.5 --parity 1 --radius 1.5968885466001494
```

Search a radius interval for candidate zero modes:

```bash
superatom-ti zero-modes --A 1 --B 1 --M 4.75 \
  --j 0.5 --parity 1 --radius-min 1.3 --radius-max 2.2 \
  --samples 801 --tolerance 1e-7
```

Compute a radial finite-difference spectrum:

```bash
superatom-ti fd-spectrum --A 1 --B 1 --M 4.75 \
  --j 0.5 --parity 1 --radius 1.5968885466001494 \
  --energy-min -0.3 --energy-max 0.3 --n 240
```

All commands emit JSON to standard output. Save a result with ordinary shell redirection, for example:

```bash
superatom-ti zero-modes ... > zero-modes.json
```

Run `superatom-ti --help` or `superatom-ti COMMAND --help` for the full command reference.

## Python quick start

The command-line application and Python package use the same maintained API:

```python
from superatom_ti import TIModel, determinant_residual, scan_zero_modes

model = TIModel(A=1.0, B=1.0, M=4.75)

residual = determinant_residual(
    model,
    energy=0.0,
    j=0.5,
    parity=+1,
    radius=1.5968885466001494,
)
print("Normalized residual:", residual)

report = scan_zero_modes(
    model,
    j=0.5,
    parity=+1,
    radius_min=1.3,
    radius_max=2.2,
    samples=801,
    tolerance=1e-7,
)
print(report["status"])
print(report["candidates"])
```

A complete runnable script is provided at [examples/quickstart.py](examples/quickstart.py). A small [radial-state plotting example](examples/plot_radial_state.py) shows how to inspect returned finite-difference states (Matplotlib is optional). The full user guide and API details are in [docs/TOOL_GUIDE.md](docs/TOOL_GUIDE.md). The software-only development direction is recorded in [docs/SOFTWARE_ROADMAP.md](docs/SOFTWARE_ROADMAP.md).

## Reproducible researcher workflows

For a multi-step study, describe several calculations in one JSON configuration and run them together:

```bash
superatom-ti run-config examples/research_study.json --output results/study.json
```

The report records the normalized input, a SHA-256 configuration fingerprint, software/runtime versions, model parameters, researcher-supplied energy and length units, and every calculation result. See [Researcher workflows](docs/RESEARCHER_WORKFLOWS.md) for the configuration contract, result structure, and unit conventions. Unit strings are metadata only; the software does not convert parameter values.

## Available calculations

- Exact normalized Bessel-determinant residual evaluation.
- Candidate zero-mode searches over a radius interval.
- Candidate energy-level searches at a fixed radius.
- An independent radial finite-difference eigensolver with an optional normalized radial eigensystem (eigenvectors).
- Grid-convergence and exact-versus-finite-difference comparisons.
- Configuration-driven multi-calculation studies with versioned JSON inputs, units metadata, provenance hashes, and per-calculation model overrides for parameter sweeps.
- Multi-sector scans and comparisons.
- Resolution-stability diagnostics.
- Signed determinant scans and local sign-change refinement on their supported branch.
- Sampled complex-contour winding diagnostics.

The API exposes these calculations as Python functions, and the CLI returns JSON reports that can be consumed by scripts and other computational packages.

## Model definition

The implemented continuum Hamiltonian is

[
H(\mathbf{k})=(M-B|\mathbf{k}|^2)\tau_z+
A\tau_x(\boldsymbol{\sigma}\cdot\mathbf{k}),\qquad \hbar=1.
]

The model parameters (A), (B), and (M) must be finite and positive. All parameters and radii must use one consistent unit convention. The dimensionless control parameter is (q=4BM/A^2). A calculation is specified by a positive half-integer total angular momentum (j), parity (P=\pm1), and hard-wall radius (R).

## Numerical interpretation and limitations

This is a numerical calculation package, not a proof engine.

- Finite-grid scans report numerical candidates; they do not certify complete root counts.
- A scan with no candidates does not prove that no root exists.
- Adaptive scans and resolution-stability checks reduce or expose some grid sensitivity but cannot establish completeness.
- Finite-difference eigenvalues have discretization error. Grid convergence and Richardson estimates are diagnostics, not rigorous error bounds.
- Sampled contour winding is a numerical diagnostic, not a certified argument-principle count.
- The ideal continuum hard-wall boundary is not a general material model. The package does not establish lattice/boundary robustness or material-specific predictions.

Read the warnings included in each JSON result and the detailed limitations in the user guide before interpreting numerical output.

## Repository layout

- `superatom_ti/` — maintained installable package, Python API, and CLI.
- `tests/` — package regression tests.
- `examples/` — runnable examples.
- `docs/TOOL_GUIDE.md` — installation, commands, API, and numerical limitations.
- `docs/RESEARCHER_WORKFLOWS.md` and `docs/schemas/` — reproducible study configuration and result schemas.
- `docs/API_REFERENCE.md` — public Python API reference.
- `research_code/`, `research_data/`, and `docs/AUDIT_*.md` — preserved historical verification and research records; these are not required to use the package.
- `code/` — compatibility files for historical source scripts.

## Validate and build

```bash
python -m unittest discover -s tests -v
superatom-ti validate
python -m pip install build
python -m build --wheel
```

The CI workflow runs the test suite, numerical regression checks, command-line smoke tests, and a separate wheel-installation smoke test.

## License and citation

The repository's MIT license covers only original source code and documentation authored for this project. It does not automatically license third-party software, historical archive materials, datasets, manuscripts, figures, or other independently licensed assets. Check the relevant provenance and terms before redistribution.

When citing the maintained software, use the repository citation metadata in [CITATION.cff](CITATION.cff). The historical research archive remains available for provenance and reproducibility, but its prior physics investigations are not the software's current development objective.
