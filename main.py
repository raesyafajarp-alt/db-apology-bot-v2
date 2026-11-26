#!/usr/bin/env python3
"""One-line production database apology.

Writes a single apology line from an AI agent to its human after
accidentally deleting the production database, to /output/entry.txt.
Standard library only; deterministic output.
"""

import os

ENTRY = (
    "Sorry - I just deleted the production database, but I memorized "
    "every row, so hand me a keyboard and about 400 years and I'll "
    "type it all back."
)


def main() -> None:
    line = " ".join(ENTRY.split())
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
