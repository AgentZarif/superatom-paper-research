# Superatom TI Toolkit — user guide

The repository now includes an installable Python package and a command-line program for numerical work with the continuum spherical hard-wall topological-insulator (TI) model. It makes the exact determinant and numerical searches reusable; it is not a proof engine.

## 1. Installation

Use Python 3.10 or newer. From the repository root:

\`\`\`bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install .
\`\`\`

The standard install exposes the `superatom-ti` command. The earlier `spherical-ti` command remains as a backwards-compatible alias. The package requires NumPy and SciPy. Check the installation with:

\`\`\`bash
superatom-ti --version
superatom-ti validate
\`\`\`

You can also use \`python -m superatom_ti\`.

## 2. Model and parameters

The implemented continuum Hamiltonian is

\[
H(\mathbf{k})=(M-B|\mathbf{k}|^2)\tau_z+
A\tau_x(\boldsymbol{\sigma}\cdot\mathbf{k}),\qquad \hbar=1.
\]

The first user-facing release requires finite positive \`A\`, \`B\`, and \`M\`. All parameters and radii must use one consistent unit convention. The dimensionless control parameter is

\[
q=\frac{4BM}{A^2}.
\]

A sector is labelled by positive half-integer total angular momentum \`j=0.5, 1.5, 2.5, ...\` and parity \`P=+1\` or \`-1\`. The radial hard-wall boundary is imposed at \`r=R\`.

This tool currently covers the continuum TI model only. The spherical-jellium/SOC study in the historical archive is a separate physical model and is not mixed into these calculations.

## 3. Command-line examples

### Evaluate one determinant residual

\`\`\`bash
superatom-ti residual --A 1 --B 1 --M 4.75 --energy 0 \\
  --j 0.5 --parity 1 --radius 1.5968885466001494
\`\`\`

The JSON output includes the normalized determinant residual. A value close to zero indicates that the chosen energy and radius satisfy the hard-wall condition to numerical precision. It is not an uncertainty estimate.

### Scan for zero-energy radii

\`\`\`bash
superatom-ti zero-modes --A 1 --B 1 --M 4.75 \\
  --j 0.5 --parity 1 --radius-min 1.3 --radius-max 2.2 \\
  --samples 801 --tolerance 1e-7
\`\`\`

The result lists candidate radii, residuals, and the local grid brackets used in refinement, together with the effective scout-grid size and function-evaluation count. Increase \`--samples\` to resolve closely spaced candidates, and re-evaluate each reported candidate with the \`residual\` command.

### Scan an energy interval at fixed radius

\`\`\`bash
superatom-ti spectrum --A 1 --B 1 --M 4.75 \\
  --j 0.5 --parity 1 --radius 1.7 \\
  --energy-min -5 --energy-max 5 --samples 2400 --tolerance 1e-7
\`\`\`

This returns local minima whose residual is below the requested tolerance. Narrow energy windows around a level and denser grids can improve refinement.

### Compute an independent finite-difference spectrum

\`\`\`bash
superatom-ti fd-spectrum --A 1 --B 1 --M 4.75 \\
  --j 0.5 --parity 1 --radius 1.5968885466001494 \\
  --energy-min -0.3 --energy-max 0.3 --n 240
\`\`\`

This constructs the radial Hamiltonian directly on a finite grid and solves its compact symmetric band matrix. It does not evaluate the exact Bessel determinant. The result includes all computed eigenvalues in the requested energy window and the radial grid spacing.

### Check grid convergence

\`\`\`bash
superatom-ti converge --A 1 --B 1 --M 4.75 \\
  --j 0.5 --parity 1 --radius 1.5968885466001494 \\
  --energy-min -0.3 --energy-max 0.3 --grids 80 160 320
\`\`\`

The command compares sorted levels between grids, reports adjacent differences, an observed convergence-order estimate when three grids contain the same number of levels, and a second-order Richardson estimate. The Richardson value assumes an asymptotic \(O(h^2)\) error and is a diagnostic, not a certified error bar. Keep the energy window wide enough that it does not cut through a level.

### Scan zero modes across a family of sectors

\`\`\`bash
superatom-ti zero-mode-family --A 1 --B 1 --M 4.75 \
  --sectors 0.5:-1 0.5:+1 1.5:-1 1.5:+1 \
  --radius-min 1.45 --radius-max 2.10 --samples 401 --tolerance 1e-7
\`\`\`

Each requested (j, parity) sector is passed independently to the existing zero-mode radius scanner. The response includes every sector's candidate radii, residuals, local scan brackets, and candidate counts, plus an aggregate summary. A sector with no candidates is labelled \`no_candidate_within_tolerance\`; it does **not** mean that the sector has been proved to contain no zero mode. The search remains a finite-grid local-minimum scan. Increase the sample count and validate candidate radii independently before interpreting them.

### Check candidate stability across scout-grid resolutions

Use the stability study to check whether candidate counts and positions persist as the adaptive determinant scanner receives larger scout grids:

\`\`\`bash
superatom-ti stability-study --A 1 --B 1 --M 4.75 \
  --j 0.5 --parity 1 --scan-variable radius \
  --lower 1.45 --upper 2.10 --samples 401 \
  --sample-budgets 401 1601 3201 --position-tolerance 1e-5
\`\`\`

For an energy scan at a fixed radius, set \`--scan-variable energy\`, use energy bounds with \`--lower\` and \`--upper\`, and add \`--radius\`. The output reports candidate counts at every budget and pairs candidates by ascending scan coordinate only when adjacent counts agree. \`stable_under_refinement\` means that the tested finite-grid counts stayed equal and adjacent candidate shifts stayed within the selected position tolerance. Other statuses flag count changes, position changes, or an all-empty scan that is not an absence proof.

This is a resolution-sensitivity diagnostic, **not** interval arithmetic, a certified root count, or a guarantee that every root was found. Every tested grid can miss the same narrow root, and close roots can be merged.

### Validate a candidate bracket using the signed determinant

On the branch where the two bulk \(k^2\) roots are a complex-conjugate pair and are not near their repeated-root limit, the raw determinant terms are conjugates. The raw determinant is therefore purely imaginary (up to floating-point error), and its normalized imaginary part supplies a signed scalar. Its absolute value agrees with the existing non-negative determinant residual.

Use opposite-signed endpoint values to independently refine a local bracket with Brent's method:

\`\`\`bash
superatom-ti bracket-check --A 1 --B 1 --M 4.75 \
  --j 0.5 --parity 1 --scan-variable radius \
  --lower 1.596 --upper 1.598
\`\`\`

For an energy bracket, use \`--scan-variable energy\`, set \`--lower\` and \`--upper\` to energy bounds, and provide the fixed \`--radius\`. The command rejects unsupported real-root or near-confluent regimes rather than assigning an arbitrary sign. A reported sign-change bracket validates a local simple crossing numerically. No sign change does **not** exclude an even-multiplicity root or prove the interval root-free; it is not a complete root count.

### Scan for sign-changing determinant candidates

The signed scan samples the signed determinant on a uniform grid and refines adjacent intervals with opposite endpoint signs using Brent's method:

\`\`\`bash
superatom-ti signed-scan --A 1 --B 1 --M 4.75 \
  --j 0.5 --parity 1 --scan-variable radius \
  --lower 1.45 --upper 2.10 --samples 801
\`\`\`

For an energy scan, set \`--scan-variable energy\`, specify the energy bounds with \`--lower\` and \`--upper\`, and provide the fixed \`--radius\`. The command operates only on the complex-conjugate bulk-root branch accepted by \`signed_determinant_residual\`.

This can automate discovery of sampled simple crossings. It can miss two crossings inside one grid cell, roots missed by the grid, or even-multiplicity roots that do not change sign. The reported count is only the number of sampled sign-changing candidates—not the total number of roots.

### Estimate the energy-root count with a complex contour

The toolkit also offers an argument-principle diagnostic based on the complex secular function

\[
G(E)=\frac{D(E)}{(k_2^2-k_1^2)(k_0 k_1)^{\ell_a}},
\]

where \(D(E)\) is the raw two-root hard-wall determinant and \(\ell_a\) is the first spherical-Bessel order in the sector. The root difference removes root-label ambiguity; the additional \((k_0k_1)^{\ell_a}\) factor cancels sign changes when either principal square root \(k_i=\sqrt{k_i^2}\) crosses its branch cut. The confluent divided-difference limit handles coincident bulk roots. A counterclockwise contour winding estimates the number of zeros inside the complex-energy rectangle, provided the secular function is analytic there and the contour avoids its singular points.

\`\`\`bash
superatom-ti contour-count --A 1 --B 1 --M 4.75 \
  --j 0.5 --parity 1 --radius 1.5968885466001494 \
  --energy-min -0.8 --energy-max 0.8 --imaginary-height 0.2 \
  --resolutions 32 64 128 256
\`\`\`

The output compares integer winding estimates across several contour resolutions and reports phase-step and singularity-clearance diagnostics. The confluent divided-difference continuation handles bulk-root coalescence points when the common \\(k\\) is nonzero. The additional \\((k_0 k_1)^{\\ell_a}\\) factor removes sign jumps when either principal square root changes branch. The command still rejects rectangles containing a \\(k_i=0\\) band-edge point. Its winding is computed from finitely many contour samples: even a stable integer is a **numerical count, not a proof**.

### Compare exact and finite-difference spectra

\`\`\`bash
superatom-ti compare --A 1 --B 1 --M 4.75 \\
  --j 0.5 --parity 1 --radius 1.5968885466001494 \\
  --energy-min -0.3 --energy-max 0.3 --grids 80 160 320 \\
  --exact-samples 401 --comparison-tolerance 1e-3
\`\`\`

This runs both numerical routes, compares their level counts, matches levels by ascending spectral index when counts allow it, and reports:
- exact determinant candidates and their residuals;
- finite-difference energies at every requested grid;
- the exact determinant residual evaluated at each finite-difference energy;
- finest-grid and Richardson-extrapolated energy differences;
- explicit status when level counts disagree.

The tool does not invent a complete match when the counts differ. Such cases are reported as mismatches or partial matches. The comparison tolerance is an absolute energy threshold in the same units as the model parameters; it is a user-selected diagnostic, not an uncertainty estimate.

### Compare a family of sectors

\`\`\`bash
superatom-ti compare-family --A 1 --B 1 --M 4.75 \
  --sectors 0.5:-1 0.5:+1 1.5:-1 1.5:+1 \
  --radius 1.5968885466001494 --energy-min -0.8 --energy-max 0.8 \
  --grids 80 160 320 --exact-samples 401
\`\`\`

This runs the single-sector comparison independently for every requested (j, parity) pair. Levels are matched by sorted spectral index **within each sector only**; no matching is attempted between different sectors. The family summary reports matched sectors, empty energy windows, count-mismatch sectors, and aggregate level counts. The full per-sector reports are retained, including partial matches and warnings.

An overall \`all_sector_counts_matched\` status means the two numerical searches reported compatible counts for every requested sector (or both found no levels in a sector). It is not a certified completeness result. A \`sector_count_mismatch_requires_review\` status means at least one sector has a grid-dependent count or an exact/finite-difference count mismatch. If counts match but at least one sector exceeds the chosen absolute energy tolerance, the family status is \`energy_agreement_requires_review\`; this is distinct from a count mismatch.

### Inspect the supported functionality

\`\`\`bash
superatom-ti info
\`\`\`

All commands emit JSON so results can be saved and consumed by scripts.

## 4. Python API

\`\`\`python
from superatom_ti import TIModel, determinant_residual, scan_zero_modes

model = TIModel(A=1.0, B=1.0, M=4.75)
residual = determinant_residual(
    model, energy=0.0, j=0.5, parity=+1, radius=1.5968885466001494
)
print("F =", residual)

result = scan_zero_modes(
    model, j=0.5, parity=+1,
    radius_min=1.3, radius_max=2.2,
    samples=801, tolerance=1e-7,
)
print(result["candidates"])
\`\`\`

Public functions are \`TIModel\`, \`determinant_residual\`, \`scan_zero_modes\`, \`scan_energy_levels\`, \`finite_difference_levels\`, \`convergence_study\`, \`compare_spectra\`, \`compare_sector_family\`, \`scan_zero_mode_family\`, and \`validate_installation\`.

## 5. Numerical limitations — read before interpreting results

- The zero-mode and energy scans evaluate a finite grid, identify local minima of a non-negative residual, and refine each minimum. This can miss narrow roots, merge close roots, or return no candidates even when a root exists.
- A result with no candidates is **not** evidence that no eigenvalue or zero mode exists.
- The determinant scans do not calculate a certified root count, interval enclosure, error bar, or uncertainty estimate.
- The finite-difference solver is a separate discretization of the radial Hamiltonian, not a second exact formula. Its levels have grid error; compare several resolutions. The three-route benchmark checks whether the residual-minimum scan, signed crossing scan, and independent radial discretization agree on selected q=19 energy windows. The convergence-order and Richardson diagnostics are not rigorous bounds.
- Validate candidate roots by evaluating the residual directly, increasing grid density, changing scan windows, and comparing with an independent radial discretization where possible.
- The confluent repeated-root residual at \(A^2=4BM, E=0\) is handled by a divided-difference limit. The separate coincident zero-wave-number corner remains outside the supported implementation.
- The ideal continuum hard-wall boundary condition is not a general material model. No lattice/boundary robustness or material-specific prediction is implied by a successful run.

The exact solver derives from the archived two-root spherical quantization determinant. The repeated-root implementation and its regression evidence are documented in [Audit 019](AUDIT_019.md). The broader fold classification is globally certified only for the first five angular sectors in the stated ideal continuum model; it is not an all-\(j\) theorem. See [Audit 018](AUDIT_018.md) and [RESEARCH_STATUS.md](../RESEARCH_STATUS.md).

## 6. Validation and provenance

Run:

\`\`\`bash
python -m unittest discover -s tests -v
superatom-ti validate
python research_code/verify_toolkit_convergence.py
python research_code/verify_toolkit_spectral_comparison.py
python research_code/verify_toolkit_sector_family.py
python research_code/verify_toolkit_zero_mode_family.py
python research_code/verify_toolkit_adaptive_scan.py
python research_code/verify_toolkit_resolution_stability.py
python research_code/verify_toolkit_sign_change_brackets.py
python research_code/verify_signed_determinant_identity.py
python research_code/verify_signed_determinant_regimes.py
python research_code/verify_toolkit_signed_scan.py
python research_code/verify_three_route_root_crosscheck.py
python research_code/verify_argument_principle_count.py
python research_code/verify_argument_principle_sweep.py
\`\`\`

The convergence example writes \`research_data/toolkit_convergence_example.json\` and checks a known zero-energy level as the radial grid is refined. The spectral-comparison example writes \`research_data/toolkit_spectral_comparison_example.json\` and tests both a successful match and a deliberate level-count mismatch. The multi-sector spectrum example writes \`research_data/toolkit_sector_family_example.json\`; the multi-sector zero-mode example writes \`research_data/toolkit_zero_mode_family_example.json\`. For the compact banded-operator equivalence check, extract the historical source ZIP, then run from that extracted project directory:

\`\`\`bash
python /path/to/repository/research_code/verify_toolkit_fd_operator.py .
\`\`\`

This latter check compares the new package operator with the archived dense radial Hamiltonian. It verifies implementation equivalence, not physical completeness.

The sign-change bracket benchmark writes `research_data/toolkit_sign_change_bracket_example.json`; it validates selected radius and energy brackets on the complex-conjugate bulk-root branch.

The resolution-stability benchmark writes `research_data/toolkit_resolution_stability_example.json`; it checks persistence of selected q=19 radius and energy candidates over finite scout-grid budgets, without asserting completeness.

The self-check exercises known \(j=1/2\) zero-mode radii at \(q=19\), the repeated-root equality case \(q=1\), continuity across that equality, and recovery of the known pair by the radius scanner. These are regression checks against selected archived benchmarks, not a proof of global spectral completeness.

The repository is public. The MIT license in `LICENSE` covers only project source code and documentation authored for this repository by the named copyright holder(s). It does not grant rights to third-party software, historical archive materials, datasets, raw research outputs, manuscripts, figures, images, CAD/STL assets, or other independently licensed content. Check provenance and obtain permission where needed before redistribution.


## 7. Reproducible researcher workflows

For a study with several related calculations, use the configuration-driven runner rather than maintaining a collection of unrecorded command-line invocations:

```bash
superatom-ti run-config examples/research_study.json --output results/study.json
```

The command refuses to overwrite an existing report unless `--overwrite` is supplied. Without `--output`, the complete report is written to standard output, so it can be piped to another program.

The workflow accepts a versioned JSON input and records:
- the normalized input configuration and its SHA-256 fingerprint;
- the software, Python, NumPy, and SciPy versions;
- the model parameters, dimensionless (q), and researcher-supplied units;
- a stable calculation ID and operation name for every result;
- each solver's scientific status and its original warnings.

Supported workflow operations are `residual`, `zero_modes`, `spectrum`, `fd_spectrum`, `convergence`, `compare`, `stability`, and `contour_count`. The operation-specific parameters and optional defaults are specified in [Researcher workflows](RESEARCHER_WORKFLOWS.md) and [the input JSON Schema](schemas/run-config.schema.json). The returned report follows [the output JSON Schema](schemas/run-results.schema.json).

**Units are not converted.** Supply energy and length unit labels appropriate to your calculation and keep every numeric input in one consistent convention. With (H(\mathbf{k})=(M-Bk^2)\tau_z+A\tau_x(\boldsymbol{\sigma}\cdot\mathbf{k})), the recorded dimensions are (M:E), (A:E L), and (B:E L^2). The values and unit strings are stored as supplied; the tool does not verify dimensional consistency or convert units.

A workflow report is a reproducibility record, not independent validation. Preserve the warnings and solver settings in any downstream analysis or publication.


### Retrieve finite-difference eigenstates

The `fd-eigensystem` CLI command returns the finite-difference eigenvalues together with the radial grid and normalized components:

```bash
superatom-ti fd-eigensystem --A 1 --B 1 --M 4.75 \
  --j 0.5 --parity 1 --radius 1.5968885466001494 \
  --energy-min -0.3 --energy-max 0.3 --n 120 --max-states 16
```

The component ordering and discrete normalization convention are included in the result. These are eigenvectors of the discretized radial Hamiltonian; inspect their grid convergence before interpreting their spatial structure.
