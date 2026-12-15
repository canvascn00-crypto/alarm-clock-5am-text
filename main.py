#!/usr/bin/env python3
"""Write the entry text for the make.fun competition: The 5 A.M. Alarm Clock Text-Off."""

import os
from pathlib import Path

TEXT = 'I am awake, the room is awake, and your excuses were marked as read an hour ago.'

def validate(text: str) -> None:
    """Enforce the format: one line, 1-140 characters, ending in a period."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")


def main() -> None:
    validate(TEXT)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(output, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
