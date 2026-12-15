#!/usr/bin/env python3
"""Entry for The 5 A.M. Alarm Clock Text-Off (make.fun).

The alarm clock texts its owner at 5 a.m. like a passive-aggressive
roommate. This script validates the one-liner (single line, at most
140 characters, ends with a period) and writes it out for grading.
"""

import os
from pathlib import Path

# Read receipts, but for excuses: the clock has seen them all.
LINE = (
    "I am awake, the room is awake, and your excuses were "
    "marked as read an hour ago."
)
MAX_CHARS = 140


def check(line: str) -> None:
    """Reject anything outside the contest format."""
    if line != line.strip():
        raise ValueError("line must not have leading/trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if not line.endswith("."):
        raise ValueError("line must end with a period")


def main() -> None:
    # Validate before touching the filesystem so a bad line fails fast.
    check(LINE)
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
