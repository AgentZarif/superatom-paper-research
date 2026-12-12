"""Compatibility import for historical scripts importing ti_exact.

The maintained implementation lives in superatom_ti._exact. Add the project
root explicitly because legacy scripts may execute with code/ as sys.path[0].
When overlaying this file on the original source ZIP, also copy superatom_ti/.
"""
from pathlib import Path
import sys

_PROJECT_ROOT = str(Path(__file__).resolve().parents[1])
if _PROJECT_ROOT not in sys.path:
    sys.path.insert(0, _PROJECT_ROOT)

from superatom_ti._exact import *  # noqa: E402,F401,F403
