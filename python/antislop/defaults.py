"""Packaged defaults for the Antislop Python CLI."""

from __future__ import annotations

PLUGIN_MODULES = [
    "antislop.import_rules_checker",
    "antislop.parameter_return_checker",
]

ENABLED_MESSAGES = [
    "prefer-shorter-import",
    "import-not-in-all",
    "return-parameter-unchanged",
    "useless-return",
    "unused-argument",
]

PROJECT_ROOT_MARKERS = [
    ".git",
    "pyproject.toml",
    "setup.py",
    "setup.cfg",
    "tox.ini",
]

PYLINT_INIT_HOOK = "import sys; sys.path.insert(0, '.')"
