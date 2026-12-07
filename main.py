#!/usr/bin/env python3
"""The One-Line Excuse-Off - single-line entry writer.

Drops one excuse line into the grader output directory.
"""

import os
import sys

ENTRY = (
    "The feature flag was set to 10% of users. It counted the database "
    "as a user, and the database has now opted out of existing."
)


def pick_output_dir():
    """Return the directory the grader reads the entry from."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    target_dir = pick_output_dir()
    os.makedirs(target_dir, exist_ok=True)
    entry_path = os.path.join(target_dir, "entry.txt")
    line = ENTRY.strip()
    if not 1 <= len(line) <= 180:
        raise ValueError("entry must be 1-180 characters")
    with open(entry_path, "w", encoding="utf-8") as out:
        out.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
