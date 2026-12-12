"""Compatibility import for historical scripts importing ti_exact.

The maintained implementation lives in superatom_ti._exact. When overlaying
this file on the original source ZIP, also copy the superatom_ti directory.
"""
from superatom_ti._exact import *  # noqa: F401,F403
