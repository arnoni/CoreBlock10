# Design

## Goals

CoreBlock Trio should be easy to bootstrap from a fresh checkout, deterministic
to validate, and explicit about configuration. The current scaffold emphasizes a
small command-line surface and reproducible uv workflows.

## Command flow

1. A user invokes `python -m coreblock_trio.run_coreblock_trio` or `python -m coreblock_trio.cli`.
2. CLI arguments are parsed by `coreblock_trio.cli`.
3. When `--bootstrap` is present, the bootstrap path validates that startup
   wiring is available and exits successfully.

## Configuration

Configuration is represented as JSON for portability. `config.example.json`
contains safe defaults and should be copied before local customization.

## Non-goals

- Shipping the project as a built wheel or editable package.
- Adding runtime dependencies before the application requires them.
- Storing secrets in repository configuration files.
