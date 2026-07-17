#!/usr/bin/env python3
"""Create a new dated CV knowledge base without overwriting an existing edition."""

import argparse
from datetime import date
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--date", default=date.today().isoformat())
    parser.add_argument("--prefix", default="CV_Knowledge_Base")
    parser.add_argument(
        "--template",
        type=Path,
        default=Path(__file__).resolve().parents[1]
        / "assets"
        / "cv-knowledge-base-template.md",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output_dir = args.output_dir.expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / f"{args.prefix}_{args.date}.md"
    if destination.exists():
        raise SystemExit(f"Refusing to overwrite existing edition: {destination}")
    text = args.template.read_text(encoding="utf-8")
    text = text.replace("YYYY-MM-DD", args.date, 1)
    destination.write_text(text, encoding="utf-8")
    print(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
