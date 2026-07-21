# CoreBlock Trio

CoreBlock Trio is configured as a Python 3.12 uv project. The repository uses
PEP 621 metadata in `pyproject.toml`, pins the local interpreter with
`.python-version`, and keeps uv in project mode with `package = false`.

## Recommended uv workflow

Install dependencies into a local `.venv` and include the development tools:

```bash
uv sync --dev
```

Run the bootstrap workflow through uv:

```bash
uv run python -m coreblock_trio.run_coreblock_trio --bootstrap --config config.example.json
```

Run the CLI without bootstrapping:

```bash
uv run python -m coreblock_trio.run_coreblock_trio --config config.example.json
```

Run tests and linting:

```bash
uv run pytest
uv run ruff check .
```

When dependency metadata changes, refresh the lockfile with:

```bash
uv lock
```

## Manual virtualenv fallback

If uv is unavailable, create and activate a Python 3.12 virtual environment
manually, install the project dependencies, and preserve the same `--bootstrap`
usage pattern:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install pytest==8.3.5 ruff==0.11.13
python -m coreblock_trio.run_coreblock_trio --bootstrap --config config.example.json
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
python -m coreblock_trio.run_coreblock_trio --bootstrap --config config.example.json
```
