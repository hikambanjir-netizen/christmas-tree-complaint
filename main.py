#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes the tree's single sentence to /output/entry.txt (UTF-8).
Set ENTRY_OUTPUT to override the destination for local testing.
"""

import os
from pathlib import Path

LINE = (
    "You watered me once, on December 3rd, then wondered this morning "
    "why I look like I stayed up all night holding your star — I did."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert "\n" not in line, "entry must be a single line"
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
