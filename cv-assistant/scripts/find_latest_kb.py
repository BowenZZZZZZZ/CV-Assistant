#!/usr/bin/env python3
"""Print the newest valid dated CV knowledge-base path."""

import argparse
import re
from datetime import date
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("--prefix", default="CV_Knowledge_Base")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    directory = args.directory.expanduser().resolve()
    pattern = re.compile(
        rf"^{re.escape(args.prefix)}_(\d{{4}}-\d{{2}}-\d{{2}})\.md$"
    )
    candidates = []
    for path in directory.glob(f"{args.prefix}_*.md"):
        match = pattern.match(path.name)
        if not match:
            continue
        try:
            stamp = date.fromisoformat(match.group(1))
        except ValueError:
            continue
        candidates.append((stamp, path))
    if not candidates:
        raise SystemExit(f"No dated knowledge base found in {directory}")
    print(max(candidates, key=lambda item: item[0])[1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
