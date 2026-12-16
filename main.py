#!/usr/bin/env python3
"""Write a one-line prediction about ordinary life in 2030."""

import os

ENTRY = (
    "In 2030, our fridge will order milk before we run out, "
    "yet we will still stare into it hoping for a better dinner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
