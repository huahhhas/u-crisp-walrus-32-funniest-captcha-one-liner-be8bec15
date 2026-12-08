#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun bounty entry.

Writes a single line, spoken by the CAPTCHA itself, to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "I've already decided you're a robot — this checkbox is just "
    "here so you feel involved."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
