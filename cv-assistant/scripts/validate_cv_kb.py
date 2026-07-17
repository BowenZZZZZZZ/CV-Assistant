#!/usr/bin/env python3
"""Check structural completeness of a CV knowledge-base Markdown file."""

import argparse
import re
from pathlib import Path


REQUIRED_HEADINGS = [
    "Governance",
    "Identity and contact",
    "Timeline",
    "Education",
    "Employment and research experience",
    "Projects and evidence stories",
    "Publications and outputs",
    "Skills with evidence",
    "Target directions",
    "Dynamic checks",
    "Forbidden or downgraded claims",
    "Evidence index",
    "User annotations and open questions",
]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("knowledge_base", type=Path)
    args = parser.parse_args()
    text = args.knowledge_base.read_text(encoding="utf-8")
    headings = {
        re.sub(r"^\d+\.\s*", "", item).strip().casefold()
        for item in re.findall(r"^##\s+(.+?)\s*$", text, flags=re.MULTILINE)
    }
    missing = [
        heading
        for heading in REQUIRED_HEADINGS
        if heading.casefold() not in headings
    ]
    if missing:
        print("Missing required sections:")
        for heading in missing:
            print(f"- {heading}")
        return 1
    if len(text.splitlines()) < 60:
        print("Knowledge base is structurally valid but unusually short.")
    else:
        print("Knowledge base structure is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
