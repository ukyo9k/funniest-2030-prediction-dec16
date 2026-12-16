#!/usr/bin/env python3
"""Write a one-line prediction about ordinary life in 2030.

The make.fun gate requires UTF-8 text of 1 to 160 characters in
/output/entry.txt. This program validates its single line against
that contract before writing, so a future edit cannot silently
produce an invalid entry.
"""

import os

ENTRY = (
    "In 2030, our fridge will order milk before we run out, "
    "yet we'll still stare into it hoping a better dinner has appeared."
)

MAX_CHARACTERS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Raise ValueError unless *entry* is one non-empty line in range."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARACTERS} characters, got {len(entry)}"
        )
    # Fail early if the line could not be written as UTF-8.
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
