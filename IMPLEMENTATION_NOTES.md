# Implementation Notes

## Project layout

CoreBlock Trio is intentionally configured as a uv-managed script-style project
rather than an installable package. The `tool.uv.package = false` setting keeps
`uv sync` focused on dependency management while commands run modules directly
from the repository checkout.

## Runtime entry points

- `coreblock_trio/run_coreblock_trio.py` is the package-local runner for local usage.
- `coreblock_trio.cli` owns argument parsing and bootstrap behavior.
- `config.example.json` provides a copyable starting point for local settings.

## Dependency policy

Runtime dependencies are currently empty. Development dependencies are pinned
exactly in `pyproject.toml` and resolved in `uv.lock` so validation remains
repeatable across machines.
