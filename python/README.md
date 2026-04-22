# Antislop Python

## Description

Antislop Python packages Antislop's Python lint rules as a portable CLI.

The goal is to let any Python developer run Antislop's bundled pylint rules against their own repository without copying plugin files into their project and without maintaining per-repo Antislop config.

V1 is intentionally simple:

- lint engine: `pylint`
- rule source of truth: this Antislop repository
- distribution target: `uvx`
- command name: `antislop`

## Goals

- Expose a single portable command: `antislop`
- Bundle custom pylint plugins inside this package
- Make the Antislop package itself the source of truth for enabled rules and defaults
- Keep target-repo setup minimal so the command is easy to use in local workflows and CI/CD

## Repository Layout

```text
antislop/
├── python/
│   ├── README.md
│   └── antislop/
│       ├── __init__.py
│       ├── import_rules_checker.py
│       └── parameter_return_checker.py
└── typescript/
```

## How It Will Work

The Python package will expose a console entrypoint from `pyproject.toml`:

```toml
[project.scripts]
antislop = "antislop.cli:main"
```

That CLI will:

- preload Antislop's bundled pylint plugins
- apply Antislop's packaged rule defaults
- run linting against a target repository or path
- avoid requiring target repositories to define their own Antislop config in v1

## Usage

### Target `uvx` usage

Once packaging is wired up, the intended interface is:

```bash
uvx --from git+https://github.com/<org>/antislop antislop /path/to/repo
```

Examples:

```bash
uvx --from git+https://github.com/<org>/antislop antislop .
uvx --from git+https://github.com/<org>/antislop antislop /home/user/my-python-project
```

### Local source usage during development

Planned local development flow:

```bash
cd ~/antislop/python
uvx --from . antislop /path/to/repo
```

Depending on the final scaffold, local execution may also support:

```bash
python -m antislop /path/to/repo
```

## Configuration Model

V1 is designed around Antislop-owned defaults.

That means:

- Antislop's packaged code defines the default plugin list
- Antislop's packaged code defines the default enabled messages
- Antislop's packaged code defines autodetection behavior for local import prefixes
- target repositories should not need a `[tool.antislop]` section in v1

`pyproject.toml` is still required for packaging metadata and CLI entrypoints, but not as a target-repo configuration surface for v1.

## Intended CI/CD Usage

The point of the `antislop` shell command is to make CI integration straightforward.

Example shape:

```bash
uvx --from git+https://github.com/<org>/antislop antislop .
```

This should fit easily into:

- GitHub Actions
- GitLab CI
- CircleCI
- Buildkite
- pre-commit hooks
- local shell scripts

## Current Status

Current state:

- custom pylint rule files have been copied into `python/antislop/`
- packaging metadata and CLI entrypoint are not scaffolded yet
- usage examples in this README describe the intended interface, not a completed implementation

## Next Steps

- add `python/pyproject.toml`
- add `antislop/cli.py`
- add packaged runtime defaults for plugins and enabled messages
- validate the `uvx` execution flow against a real Python repository
