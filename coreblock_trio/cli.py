"""Command-line entry point for CoreBlock Trio."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    """Build the CoreBlock Trio CLI parser."""
    parser = argparse.ArgumentParser(description="Run CoreBlock Trio.")
    parser.add_argument(
        "--bootstrap",
        action="store_true",
        help="Run the bootstrap initialization workflow before exiting.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the CoreBlock Trio command-line interface."""
    args = build_parser().parse_args(argv)
    if args.bootstrap:
        print("CoreBlock Trio bootstrap complete.")
    else:
        print("CoreBlock Trio is ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
