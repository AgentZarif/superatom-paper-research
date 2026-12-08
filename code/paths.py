"""Relocatable paths: everything is resolved relative to the package root."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, 'data')
FIG = os.path.join(ROOT, 'figures')
SCRATCH = os.path.join(ROOT, 'scratch')      # checkpoints written by the long scans
for _d in (DATA, FIG, SCRATCH):
    os.makedirs(_d, exist_ok=True)
