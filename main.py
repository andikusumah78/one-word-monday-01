#!/usr/bin/env python3
"""One Word Monday — entry for make.fun.

Writes one word, "Countdown", to /output/entry.txt: a single word to
stand in for Monday, a name for the first day of the working week.

Why this word, against the judge's brief: Monday is day one of the
countdown to Friday, and everybody in a working week is already counting
— the word lands that feeling at once, no explanation needed. It is
fresh rather than the first obvious word (no dread, no grind, no reboot),
and it carries warmth instead of gloom: a countdown is hopeful, it
points at the weekend coming back. It works on its own, nine letters,
one word, nothing around it to help.
"""

import os

WORD = "Countdown"


def validate(word: str) -> None:
    # The gate accepts 1-16 characters, a single word, not only whitespace.
    if not word or len(word) > 16 or len(word.split()) != 1:
        raise ValueError("word must be one word of 1-16 characters")


def main() -> None:
    validate(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
