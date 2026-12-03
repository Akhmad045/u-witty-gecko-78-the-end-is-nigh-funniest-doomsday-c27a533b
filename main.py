#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun entry.

Writes one doomsday prediction to /output/entry.txt: the day the world
ends, followed by a short funny reason. The gate allows 1–200 characters
of UTF-8 text on a single line, and an exact tie on Judge win rate goes
to the smaller text, so the line stays short on purpose.
"""

import os

# The leap day is the joke's engine: February 29 only exists once every
# four years, so it is the one date that can plausibly come to collect.
# 2032 is a leap year, so the date is real; a made-up date would break
# the fit between the day and the reason the judge scores on.
ENTRY = "February 29, 2032: the leap day finally demands four years of backdated interest — and collects it in person."

MAX_CHARS = 200


def main():
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or not text.strip():
        raise SystemExit("entry must be one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
