# Acceptance Checklist

Use this checklist before considering CoreBlock Trio ready for handoff.

## Repository setup

- [ ] Python is pinned to 3.12 in `.python-version`.
- [ ] Project metadata and uv configuration live in `pyproject.toml`.
- [ ] `uv.lock` is committed and refreshed after dependency changes.
- [ ] `config.example.json` documents the supported configuration keys.

## Bootstrap workflow

- [ ] `uv sync --dev` creates or updates the local virtual environment.
- [ ] `uv run python -m coreblock_trio.run_coreblock_trio --bootstrap --config config.example.json` completes successfully.
- [ ] Manual virtualenv usage preserves the same `--bootstrap` flag.

## Validation

- [ ] `uv run pytest` passes.
- [ ] `uv run ruff check .` passes.
