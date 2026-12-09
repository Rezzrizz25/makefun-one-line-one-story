#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun bounty entry.

A Python 3 stdlib program that writes exactly one line to /output/entry.txt:
a complete tiny story with a character, a turn, and an ending that lands.
Deterministic: no randomness, no network calls, no input.
"""

import os

STORY = (
    "When the shelter said nobody wanted the three-legged dog, eight-year-old "
    "June emptied her piggy bank on the counter and said, \u201cThen he\u2019s mine "
    "\u2014 I only have two good knees myself.\u201d"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    print(STORY)


if __name__ == "__main__":
    main()
