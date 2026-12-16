# Spherical TI Toolkit

A Python tool for exploring the **continuum spherical hard-wall topological-insulator (TI) model**, with an exact radial quantization residual and numerical candidate searches.

This repository also preserves a broader research archive. The historical spherical-jellium/SOC calculations and the spherical-TI calculations are distinct physical models; the toolkit currently implements only the spherical-TI model.

## Install and run

Requires Python 3.10+.

\`\`\`bash
python -m pip install -e .
spherical-ti --version
spherical-ti validate
\`\`\`

Evaluate the exact normalized determinant residual at a known \(j=1/2\), zero-energy radius:

\`\`\`bash
spherical-ti residual --A 1 --B 1 --M 4.75 --energy 0 \\
  --j 0.5 --parity 1 --radius 1.5968885466001494
\`\`\`

Search a radius interval for candidate zero modes:

\`\`\`bash
spherical-ti zero-modes --A 1 --B 1 --M 4.75 \\
  --j 0.5 --parity 1 --radius-min 1.3 --radius-max 2.2 \\
  --samples 801 --tolerance 1e-7
\`\`\`

The CLI emits JSON. The equivalent Python API is available from \`superatom_ti\`. Scans default to \`--strategy adaptive\`, which uses up to eight times the requested base samples and locally contracts detected candidate brackets. Set \`--max-samples\` to control the scout-grid budget or \`--strategy grid\` to reproduce the former fixed-grid scan.

An independent radial finite-difference spectrum and convergence check are also available:

\`\`\`bash
spherical-ti fd-spectrum --A 1 --B 1 --M 4.75 --j 0.5 --parity 1 \\
  --radius 1.5968885466001494 --energy-min -0.3 --energy-max 0.3 --n 240

spherical-ti converge --A 1 --B 1 --M 4.75 --j 0.5 --parity 1 \\
  --radius 1.5968885466001494 --energy-min -0.3 --energy-max 0.3 --grids 80 160 320

\`\`\`

Cross-check the exact determinant against the independent radial solver:

\`\`\`bash
spherical-ti compare --A 1 --B 1 --M 4.75 --j 0.5 --parity 1 \\
  --radius 1.5968885466001494 --energy-min -0.3 --energy-max 0.3 \\
  --grids 80 160 320 --exact-samples 401
\`\`\`

Validate the signed determinant identity at several (q>1) values and check near-confluent rejection:

```bash
python research_code/verify_signed_determinant_regimes.py
```

Validate the signed determinant identity over a sector/energy/radius test grid:

```bash
python research_code/verify_signed_determinant_identity.py
```

Estimate selected-window energy-root counts by the complex argument principle:

\`\`\`bash
spherical-ti contour-count --A 1 --B 1 --M 4.75 --j 0.5 --parity 1 \
  --radius 1.5968885466001494 --energy-min -0.8 --energy-max 0.8 \
  --imaginary-height 0.2 --resolutions 32 64 128 256
\`\`\`

The confluent divided-difference continuation includes bulk-root coalescence points, while the \\((k_0k_1)^{\\ell_a}\\) factor removes individual square-root sign jumps; \\(k_i=0\\) band-edge points remain excluded. This is a sampled contour-winding diagnostic, not a certified count.

Cross-check the contour count against three real-axis / discretized methods over several sphere radii:

```bash
python research_code/verify_argument_principle_sweep.py
```

Cross-check exact residual minima, signed crossings, and the independent finite-difference solver:

```bash
python research_code/verify_three_route_root_crosscheck.py
```

Run the same comparison across several angular-momentum/parity sectors:

\`\`\`bash
spherical-ti compare-family --A 1 --B 1 --M 4.75 \
  --sectors 0.5:-1 0.5:+1 1.5:-1 1.5:+1 \
  --radius 1.5968885466001494 --energy-min -0.8 --energy-max 0.8 \
  --grids 80 160 320 --exact-samples 401
\`\`\`

Scan zero-mode radii across several sectors in one report:

\`\`\`bash
spherical-ti zero-mode-family --A 1 --B 1 --M 4.75 \
  --sectors 0.5:-1 0.5:+1 1.5:-1 1.5:+1 \
  --radius-min 1.45 --radius-max 2.10 --samples 401 --tolerance 1e-7
\`\`\`

Check whether candidate counts and positions persist as the scout grid is refined:

\`\`\`bash
spherical-ti stability-study --A 1 --B 1 --M 4.75 --j 0.5 --parity 1 \
  --scan-variable radius --lower 1.45 --upper 2.10 \
  --samples 401 --sample-budgets 401 1601 3201
\`\`\`

Scan the q=19 radius interval for sampled sign-changing candidates:

\`\`\`bash
spherical-ti signed-scan --A 1 --B 1 --M 4.75 --j 0.5 --parity 1 \
  --scan-variable radius --lower 1.45 --upper 2.10 --samples 801
\`\`\`

The count includes only crossings detected by the finite grid; it is not a complete root count.

Independently check and refine a candidate bracket where the signed determinant changes sign:

\`\`\`bash
spherical-ti bracket-check --A 1 --B 1 --M 4.75 --j 0.5 --parity 1 \
  --scan-variable radius --lower 1.596 --upper 1.598
\`\`\`

This is restricted to the complex-conjugate bulk-root branch away from the repeated-root limit. It validates a local crossing; it is not a complete root count.

**Start with the [user guide](docs/TOOL_GUIDE.md)** for installation, commands, API usage, and numerical limitations.

## What the tool does

- Evaluates the normalized exact hard-wall determinant residual \(F(E,j,P;A,B,M,R)\).
- Scans a radius interval for candidate \(E=0\) modes.
- Scans an energy interval for candidate levels at fixed radius.
- Refines candidate minima and returns their residuals and grid brackets. Adaptive multiresolution scanning is the default; the original grid-only strategy remains available. Adaptive multiresolution scanning is the default, with the original grid-only strategy retained as an explicit option.
- Computes an independent radial finite-difference spectrum with a compact banded solver.
- Compares grid resolutions and reports convergence-order and Richardson diagnostics.
- Cross-checks exact determinant roots against finite-difference levels, including explicit count-mismatch reporting.
- Runs the same comparison over a requested family of angular-momentum/parity sectors and separately tallies count mismatches and energy-tolerance disagreements.
- Scans zero-mode radii across several sectors in one call, retaining each sector's candidates and explicit no-candidate status.
- Compares candidate counts and ordered positions across adaptive scout-grid budgets; this is a resolution diagnostic, not a completeness proof.
- Uses a signed determinant component and Brent refinement to validate selected sign-changing candidate brackets in the complex-conjugate bulk-root regime.
- Scans a finite grid for sign-changing determinant candidates and refines each sampled crossing; even roots and multiple crossings inside one grid cell may be missed.
- Estimates selected-window energy-root counts from a branch-regularized complex secular determinant using resolution-refined argument-principle winding; these remain numerical diagnostics, not certified counts.
- Runs smoke checks for known benchmark roots and the confluent repeated-root limit.
- Produces machine-readable JSON output for reproducible workflows.

## Scientific scope

The implemented Hamiltonian is

\[
H(\mathbf{k})=(M-B|\mathbf{k}|^2)\tau_z+
A\tau_x(\boldsymbol{\sigma}\cdot\mathbf{k}),\qquad \hbar=1.
\]

The arbitrary-\(j\) spherical hard-wall spectrum is prior art; reproducing it is not by itself a novelty claim. Gioia et al., *Physical Review B* **100**, 205417 (2019), DOI: [10.1103/PhysRevB.100.205417](https://doi.org/10.1103/PhysRevB.100.205417), is an important reference point. The current research audits concern parameter-resolved fold thresholds and their mathematical structure, with substantial scope limits.

**Do not interpret a finite-grid scan as a completeness proof.** A no-candidate result does not prove the absence of roots. The determinant scans do not certify root counts or uncertainties. The finite-difference solver is a separate discretization whose errors must be assessed through grid refinement; Richardson estimates are not rigorous bounds. The tool does not establish lattice/boundary robustness or material-specific predictions. The global first-fold analysis is certified only for \(j=1/2,3/2,5/2,7/2,9/2\) in the ideal continuum hard-wall model—not for all \(j\). Read the research status and audit documents before using scientific claims.

## Repository map

- \`superatom_ti/\` — installable Python package and CLI.
- \`tests/\` — package tests and regression checks.
- \`code/ti_exact.py\` — compatibility import for historical source scripts; the maintained backend is \`superatom_ti/_exact.py\`.
- \`research_code/\`, \`research_data/\`, \`docs/AUDIT_*.md\` — reproducibility scripts, audit evidence, and research history.
- \`superatom-paper-research-full.zip\` and \`.bundle\` — preserved full historical source archive and Git bundle.

## Validation

\`\`\`bash
python -m unittest discover -s tests -v
spherical-ti validate
\`\`\`

The regression suite checks selected known roots, method-to-method spectral matching, deliberate count-mismatch handling, and software edge cases. It is not a proof of physical novelty or global spectral completeness.

## Licensing and reuse

The repository is public. The MIT license in `LICENSE` applies only to project source code and documentation authored for this repository by the named copyright holder(s). It does not grant rights to third-party software, historical archive materials, datasets, raw research outputs, manuscripts, figures, images, CAD/STL assets, or other independently licensed content. Those materials remain subject to their own terms or are not licensed by `LICENSE`; check provenance and obtain permission where needed before redistribution.


## Additional archive-audit utility

The repository also includes `tools/superatom_audit.py`, a standard-library utility for checking arithmetic consistency in the archived zero-mode audit JSON. It is separate from the spherical-TI research toolkit: it does not solve the model, establish root completeness, or independently validate the physics. See [the audit tool guide](tools/README.md) and [its tests](tests/test_superatom_audit.py).

## Repository history and scope

The current branch integrates the research-toolkit checkpoint with the later repository-history corrections from `main`. The toolkit and its research scripts/data are retained; the audit utility is retained as a distinct, limited-scope helper. Historical checkpoint entries describe the state at their recorded dates and should not be read as claims about the current tree. Numerical argument-principle outputs remain sampled diagnostics, not certified root counts. No claim of a novel physical mechanism or submission readiness is made.

The repository-level MIT licence applies only to original source code and documentation authored for this repository. It does not automatically license third-party software, datasets, manuscripts, figures, images, or other independently licensed materials.
