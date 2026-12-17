# Python API reference

The package is imported as `superatom_ti`. The public API is designed around explicit model objects and structured results; command-line workflows use the same functions.

## Model

```python
from superatom_ti import TIModel

model = TIModel(A=1.0, B=1.0, M=4.75)
print(model.q)  # q = 4 B M / A^2
print(model.to_dict())
```

`A`, `B`, and `M` must be finite and positive. The parameters must use a single consistent unit convention. The package does not perform unit conversion.

## Exact determinant and candidate searches

`determinant_residual(model, energy, j, parity, radius) -> float`

Evaluates the normalized exact hard-wall determinant residual at one point.

`scan_zero_modes(model, j, parity, radius_min, radius_max, samples=1200, tolerance=1e-7, strategy="adaptive", max_samples=None) -> dict`

Searches a radius interval for candidate zero-energy roots. The report contains candidate positions, residuals, scan settings, and explicit non-certification warnings.

`scan_energy_levels(model, j, parity, radius, energy_min, energy_max, samples=1800, tolerance=1e-7, strategy="adaptive", max_samples=None) -> dict`

Searches an energy interval at fixed radius.

`scan_zero_mode_family(model, sectors, radius_min, radius_max, ...) -> dict`

Runs zero-mode scans for a sequence of `(j, parity)` sectors.

## Independent radial finite-difference methods

`finite_difference_levels(model, j, parity, radius, energy_min, energy_max, n=240) -> dict`

Returns eigenvalues from the separately assembled radial finite-difference Hamiltonian.

`finite_difference_eigensystem(model, j, parity, radius, energy_min, energy_max, n=240, max_states=64) -> dict`

Returns those eigenvalues together with the interior radial grid and two component arrays per state. The returned component ordering and discrete normalization are in the result's `basis` metadata. The arrays are finite-difference eigenvectors, not exact continuum eigenfunctions. Their inter-degenerate-subspace orientation is not canonical; compare projectors or invariant subspaces for degenerate levels.

`convergence_study(model, j, parity, radius, energy_min, energy_max, grid_sizes=(80, 160, 320)) -> dict`

Compares discretized spectra across increasing grid sizes. Richardson estimates assume second-order convergence and are diagnostics, not rigorous error bounds.

`compare_spectra(model, j, parity, radius, energy_min, energy_max, grid_sizes=(80, 160, 320), ...) -> dict`

Cross-checks determinant candidates against independently discretized levels. Count mismatches are preserved rather than silently matched.

`compare_sector_family(model, sectors, radius, energy_min, energy_max, ...) -> dict`

Performs the comparison separately for each requested sector.

## Numerical diagnostics

- `signed_determinant_residual(...)`: signed form restricted to its supported complex-conjugate bulk-root branch.
- `validate_sign_change_bracket(...)`: local sign-change refinement; not a completeness proof.
- `scan_sign_change_candidates(...)`: finite-grid sign-change scan; may miss even roots or crossings inside a grid cell.
- `resolution_stability_study(...)`: compares candidate persistence across finite scout-grid budgets.
- `argument_principle_study(...)`: sampled complex-contour winding diagnostic, not a certified count.
- `validate_installation() -> dict`: quick regression checks against selected benchmark points.

## Reproducible study runner

`execute_config(config: Mapping[str, Any]) -> dict` executes a version-1 configuration containing a model, unit labels, study metadata, and named calculations. It returns the versioned `superatom.run-results` report, including a SHA-256 hash of the normalized configuration and runtime versions.

`WorkflowConfigError` is raised for invalid configurations or failed calculations. The runner does not return a partial report that could be mistaken for a completed study.

See [Researcher workflows](RESEARCHER_WORKFLOWS.md), the [input schema](schemas/run-config.schema.json), and the [result schema](schemas/run-results.schema.json).

## Compatibility

The project is currently in the 0.x series. The API is documented, but breaking changes may still occur before 1.0.0. Research workflows should record the package version, configuration hash, and Git commit or release tag alongside derived results.
