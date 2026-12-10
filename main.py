#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes the note a neglected houseplant leaves for the person who
forgot to water it: one line, polite on the surface, cutting
underneath, with one concrete detail of plant life.
"""

import os

LINE = (
    "Don't worry about me — I've only spent three weeks drinking my own "
    "shade while my lowest leaf quietly gave up and folded itself away for good."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
