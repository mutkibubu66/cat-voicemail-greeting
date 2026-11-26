#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes one voicemail greeting, recorded by a cat, to /output/entry.txt.
Pure standard library, Python 3.13.
"""

import os

ENTRY = (
    "Hi, it's Miso. I'm busy pushing your mug off the table. "
    "Leave a message \u2014 I'll listen at 4 a.m. when I'm hungry."
)


def main() -> None:
    # Gate: the entry must be 1-120 characters of non-whitespace text.
    # The greeting is 112 characters, comfortably inside the limit.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
