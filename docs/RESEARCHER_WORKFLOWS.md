# Researcher workflows

## Why use a study configuration?

A research calculation is rarely just one CLI command. A physicist may need to evaluate a determinant at a benchmark point, scan for candidate levels, compare a separate discretization, and repeat the calculation when a parameter changes.

The workflow runner records these calculations together in one versioned input file:

```bash
superatom-ti run-config examples/research_study.json --output results/study.json
```

The configuration is intentionally explicit. It stores a study title and reference, the model parameters, the researcher's unit labels, and a list of named calculations. The output preserves the normalized input and a SHA-256 hash so that a result can be associated with the exact configuration that produced it.

## Input configuration

The format is versioned by `schema_version`. The full machine-readable contract is [run-config.schema.json](schemas/run-config.schema.json).

```json
{
  "schema_version": 1,
  "study": {
    "title": "Spherical TI benchmark",
    "author": "Researcher",
    "reference": "DOI, paper, notebook, or internal note"
  },
  "model": {
    "A": 1.0,
    "B": 1.0,
    "M": 4.75,
    "units": {
      "energy": "eV",
      "length": "nm",
      "convention": "hbar=1"
    }
  },
  "calculations": [
    {
      "id": "check-known-root",
      "operation": "residual",
      "parameters": {
        "energy": 0.0,
        "j": 0.5,
        "parity": 1,
        "radius": 1.5968885466001494
      }
    },
    {
      "id": "scan-zero-modes",
      "operation": "zero_modes",
      "parameters": {
        "j": 0.5,
        "parity": 1,
        "radius_min": 1.45,
        "radius_max": 2.10,
        "samples": 401,
        "tolerance": 1e-7,
        "strategy": "adaptive"
      }
    }
  ]
}
```

All calculations use the same base model unless a calculation supplies `model_overrides` containing one or more of `A`, `B`, or `M`. This permits explicit parameter sweeps in one study file: create one named calculation per parameter point, and each output row records its effective model and dimensionless q. The workflow schema is deliberately strict: unknown fields and operation names are rejected rather than silently ignored.

### Supported operations

| Operation | Purpose | Required parameters |
|---|---|---|
| `residual` | Evaluate the normalized exact determinant residual | `energy, j, parity, radius` |
| `zero_modes` | Search a radius interval for zero-energy candidates | `j, parity, radius_min, radius_max` |
| `spectrum` | Search an energy interval at fixed radius | `j, parity, radius, energy_min, energy_max` |
| `fd_spectrum` | Independent radial finite-difference eigenvalues | `j, parity, radius, energy_min, energy_max` |
| `fd_eigensystem` | Finite-difference eigenvalues and normalized radial spinor components | Same as `fd_spectrum` |
| `convergence` | Compare finite-difference results over grid sizes | Same as `fd_spectrum`, plus `grid_sizes` |
| `compare` | Compare exact-determinant candidates with finite differences | Same as `fd_spectrum`, plus exact-search settings |
| `stability` | Test candidate persistence across scan budgets | `j, parity, scan_variable, lower, upper` |
| `contour_count` | Sample a complex-energy contour winding diagnostic | `j, parity, radius, energy_min, energy_max` |

Optional settings follow the public Python API defaults. The schema and API reject unsupported parameter names. Consult `superatom-ti run-config --help` for CLI options.

## Units and dimensional conventions

The Hamiltonian is

[
H(\mathbf{k})=(M-B|\mathbf{k}|^2)\tau_z+
A\tau_x(\boldsymbol{\sigma}\cdot\mathbf{k}),\qquad \hbar=1.
]

If energy is labelled (E) and length (L), the natural parameter dimensions in this convention are:

- (M): (E)
- (A): (E L)
- (B): (E L^2)
- (R): (L)

For example, with energy in eV and length in nm, the unit labels are (M) in eV, (A) in eV·nm, (B) in eV·nm², and radius in nm.

**The tool does not convert units or validate dimensional consistency.** The unit fields are researcher-provided metadata. Ensure all inputs use one consistent convention before running calculations. A correct-looking numerical result does not repair inconsistent units.

## Finite-difference eigenstates

Use the `fd_eigensystem` operation or the direct `finite_difference_eigensystem` Python API when you need the eigenvectors, not only the energy list. The result includes the interior radial grid and two real component arrays for each state. The documented interleaved basis is `(a(r_1), b(r_1), a(r_2), b(r_2), ...)`; the components are normalized using (h\sum_i(|a_i|^2+|b_i|^2)=1). The largest-magnitude component is made non-negative to provide a repeatable global sign convention. That sign has no physical significance. Within degenerate or nearly degenerate subspaces, individual eigenvectors are not canonical and can rotate between solver/library versions; compare invariant subspaces or projectors rather than raw vectors.

These are eigenvectors of the finite-difference radial Hamiltonian, not exact continuum eigenfunctions. Compare grids before interpreting localization or derived observables. To bound output size, `max_states` defaults to 64 and may be set up to 512; if the selected energy window contains more states, the calculation asks you to narrow the window or raise the limit.

## Output report and provenance

The output follows [run-results.schema.json](schemas/run-results.schema.json). Important fields include:

- `software`: Superatom, Python, NumPy, and SciPy versions.
- `study`: title, author, tags, and reference metadata.
- `model`: (A,B,M), dimensionless (q=4BM/A^2), and supplied unit labels.
- `provenance.config_sha256`: fingerprint of the normalized input configuration.
- `provenance.executed_at_utc`: execution timestamp.
- `provenance.input_configuration`: normalized configuration used by the runner.
- `calculations`: calculation ID, operation, execution status, scientific status, and full API result.

The configuration hash identifies the normalized JSON data, not the solver implementation or runtime environment. Record the software version and, for a publication-grade record, the Git commit or release tag as well.

Use the run like this:

```bash
# Save a full report; an existing file is protected by default.
superatom-ti run-config examples/research_study.json --output results/study.json

# Replace an existing report intentionally.
superatom-ti run-config examples/research_study.json --output results/study.json --overwrite

# Emit the full report to stdout for pipelines.
superatom-ti run-config examples/research_study.json > results/study.json
```

## Python API

```python
import json
from pathlib import Path
from superatom_ti import execute_config

config = json.loads(Path("examples/research_study.json").read_text())
report = execute_config(config)

print(report["provenance"]["config_sha256"])
for calculation in report["calculations"]:
    print(calculation["id"], calculation["scientific_status"])
```

The runner raises `WorkflowConfigError` for malformed configurations or failed calculations. It does not quietly skip failed tasks: an incomplete study report is not returned as though all calculations succeeded.

## Scientific interpretation

Workflow automation improves reproducibility; it does not improve the mathematical status of the underlying solver. In particular:

- A finite-grid scan is not a certified root count.
- No candidate found is not proof of absence.
- Grid convergence and Richardson estimates are diagnostics, not rigorous error bounds.
- The finite-difference calculation is an independent discretization, not an exact second formula.
- A sampled contour winding is not a certified argument-principle count.
- The ideal continuum hard-wall model is not a material-specific or lattice-robust simulation.

Keep the full result object, including every warning and method field, in downstream analysis. Do not cite only a status string while omitting the numerical settings and limitations.
