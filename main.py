#!/usr/bin/env python3
"""Writes one original one-line excuse for being late to /output/entry.txt."""

import os

LINE = "The cat sat on my only clean shirt, and it took twenty minutes of negotiation before she'd move."


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
