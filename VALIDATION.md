# Validation

Run these commands from the repository root.

## uv workflow

```bash
uv sync --dev
uv run pytest
uv run ruff check .
uv run python -m coreblock_trio.run_coreblock_trio --bootstrap --config config.example.json
```

## Manual virtualenv fallback

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install pytest==8.3.5 ruff==0.11.13
python -m coreblock_trio.run_coreblock_trio --bootstrap --config config.example.json
```

## Expected bootstrap output

The bootstrap command should exit with status code `0` and print a message that
includes `bootstrap complete`.
