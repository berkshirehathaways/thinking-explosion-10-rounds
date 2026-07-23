"""Command entrypoint for the Thinking Explosion Ouroboros plugin."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import PLUGIN_NAME, PLUGIN_VERSION
from .contract import ROUND_PLAN
from .handoff import build_contract, write_handoff


def build_parser() -> argparse.ArgumentParser:
    """Build the dependency-free plugin CLI."""
    parser = argparse.ArgumentParser(prog="thinking-explosion")
    subparsers = parser.add_subparsers(dest="command", required=True)

    inspect_parser = subparsers.add_parser(
        "inspect", help="Inspect the plugin contract."
    )
    inspect_parser.set_defaults(handler=inspect)

    prepare_parser = subparsers.add_parser(
        "prepare", help="Prepare a Seed handoff for Ouroboros auto."
    )
    prepare_parser.add_argument("--goal", required=True)
    prepare_parser.add_argument("--starting-point", default="")
    prepare_parser.add_argument("--context", default="")
    prepare_parser.add_argument("--current-improvement", default="")
    prepare_parser.add_argument("--suspected-assumption", default="")
    prepare_parser.add_argument(
        "--output",
        type=Path,
        default=Path(".ouroboros") / PLUGIN_NAME,
    )
    prepare_parser.set_defaults(handler=prepare)
    return parser


def inspect(_args: argparse.Namespace) -> int:
    """Print the stable plugin contract without writing files."""
    print(
        json.dumps(
            {
                "name": PLUGIN_NAME,
                "version": PLUGIN_VERSION,
                "round_count": len(ROUND_PLAN),
                "rounds": [
                    {"number": item["number"], "name": item["name"]}
                    for item in ROUND_PLAN
                ],
                "commands": ["inspect", "prepare"],
                "writes": ["seed.md", "prompt.md", "auto_goal.txt", "handoff.json"],
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


def prepare(args: argparse.Namespace) -> int:
    """Write the structured contract and runtime handoff artifacts."""
    contract = build_contract(
        goal=args.goal,
        starting_point=args.starting_point,
        context=args.context,
        current_improvement=args.current_improvement,
        suspected_assumption=args.suspected_assumption,
        output_dir=args.output,
    )
    paths = write_handoff(contract)
    for path in paths:
        print(f"wrote {path}")
    return 0


def main() -> int:
    """Run the plugin CLI."""
    args = build_parser().parse_args()
    return args.handler(args)


if __name__ == "__main__":
    raise SystemExit(main())
