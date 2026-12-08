#!/bin/sh
# Reproduce every result of the paper from scratch.  Single core.
#   sh run_all.sh           full re-run: ~40 min (long jellium scans 18 min, jellium upgrade stages 10 min, rest ~12 min)
#   sh run_all.sh --quick   reuse the shipped jellium scans and jellium upgrade data (data/scan_*.npz, data/jellium_upgrades.json);
#                           re-runs the band-inverted sphere, lattice check, all analyses, figures, registry and both test suites (~10 min)
set -e
cd "$(dirname "$0")/code"
if [ "$1" != "--quick" ]; then
  python3 run_jellium_scan.py thomas  6.0   24 3.93 ../data/scan_thomas_rs393.npz  140    # surface-weighted SOC     (resumable)
  python3 run_jellium_scan.py uniform 0.006 16 3.93 ../data/scan_uniform_rs393.npz 100    # uniform SOC              (resumable)
  python3 run_jellium_scan.py central 0.30  12 3.93 ../data/scan_central_rs393.npz 100    # core-centred SOC         (resumable)
  rm -f ../data/jellium_upgrades.json
  python3 run_jellium_upgrades.py AB                                                      # thresholds, total-energy crossings, E(m) paths
  python3 run_jellium_upgrades.py D                                                       # ground-state boundaries lambda_a, lambda_b
  python3 run_jellium_upgrades.py C                                                       # r_s dependence
fi
python3 run_ti_phase.py            # (R,s) phase diagram, R_c(s), collapse data
python3 ti_lattice_check.py        # brute-force 3D lattice sphere + bulk Fu-Kane Z2
python3 run_ti_upgrades.py         # exact quantisation, R_c(j), 1/R law, zero-mode theorem, fine radius scan, surface shells
python3 analyze_jellium.py         # figures 1-3, jellium_summary.json
python3 analyze_profiles.py        # three-profile comparison, figure 6, profiles_summary.json
python3 analyze_ti.py              # figures 4-5, ti_summary.json
python3 make_upgrade_figures.py    # figures 7-8
python3 tests.py                   # 16 validation assertions
python3 tests_upgrades.py          # 10 validation assertions
python3 make_registry.py           # results_registry.json, RESULTS_REGISTRY.md, environment.json
python3 make_manifest.py           # CHECKSUMS.sha256
