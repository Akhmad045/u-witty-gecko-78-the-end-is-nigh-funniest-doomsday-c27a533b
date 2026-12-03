#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun entry.

Writes one doomsday prediction to /output/entry.txt: the day the world ends, followed by a short funny reason.
"""

import os

ENTRY = (
    "February 29, 2032: the leap day finally demands four " \
    "years of backdated interest — and collects it in person."
)

MAX_CHARS = 200


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"char count {len(ENTRY)}"
    assert "\n" not in ENTRY, "must be a single line"
    assert ENTRY.strip(), "must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
