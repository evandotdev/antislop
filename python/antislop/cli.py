"""CLI entrypoint for running Antislop's bundled pylint rules."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from .defaults import (
    ENABLED_MESSAGES,
    PLUGIN_MODULES,
    PROJECT_ROOT_MARKERS,
    PYLINT_INIT_HOOK,
)


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="antislop",
        description="Run Antislop's bundled pylint rules against a Python project.",
    )
    parser.add_argument(
        "target",
        nargs="?",
        default=".",
        help="Repository, directory, or Python file to lint.",
    )
    parser.add_argument(
        "--local-import-prefixes",
        help="Comma-separated local import prefixes passed to the import rules checker.",
    )
    parser.add_argument(
        "pylint_args",
        nargs=argparse.REMAINDER,
        help="Additional arguments forwarded to pylint after '--'.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run Antislop against the requested target."""
    args = build_parser().parse_args(argv)
    target_path = Path(args.target).expanduser().resolve()
    working_directory = determine_working_directory(target_path)
    lint_target = determine_lint_target(target_path, working_directory)

    pylint_command = [
        sys.executable,
        "-m",
        "pylint",
        f"--load-plugins={','.join(PLUGIN_MODULES)}",
        "--disable=all",
        f"--enable={','.join(ENABLED_MESSAGES)}",
        f"--init-hook={PYLINT_INIT_HOOK}",
    ]

    if args.local_import_prefixes:
        pylint_command.append(
            f"--local-import-prefixes={args.local_import_prefixes}"
        )

    pylint_command.extend(normalize_passthrough_args(args.pylint_args))
    pylint_command.append(lint_target)

    completed_process = subprocess.run(
        pylint_command,
        cwd=working_directory,
        check=False,
    )
    return completed_process.returncode


def determine_working_directory(target_path: Path) -> Path:
    """Infer a reasonable project root for pylint execution."""
    base_path = target_path if target_path.is_dir() else target_path.parent

    for candidate in (base_path, *base_path.parents):
        if has_project_marker(candidate):
            return candidate

    return base_path


def determine_lint_target(target_path: Path, working_directory: Path) -> str:
    """Return the lint target relative to the working directory when possible."""
    if target_path == working_directory:
        return "."

    try:
        return os.fspath(target_path.relative_to(working_directory))
    except ValueError:
        return os.fspath(target_path)


def has_project_marker(path: Path) -> bool:
    """Check whether a directory looks like a Python project root."""
    return any((path / marker).exists() for marker in PROJECT_ROOT_MARKERS)


def normalize_passthrough_args(pylint_args: list[str]) -> list[str]:
    """Strip the passthrough separator when present."""
    if pylint_args and pylint_args[0] == "--":
        return pylint_args[1:]
    return pylint_args
