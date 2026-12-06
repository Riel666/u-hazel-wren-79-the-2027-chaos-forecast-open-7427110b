#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

The line is "Eggs at Nine Dollars": a forecast of how chaotic the 2027 economic crisis will be, in one line of at most 140 characters. 119 characters, inside the
competition gate of 1-140 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """In 2027 the bread queue stretches past the closed bank, eggs $9 a dozen, while the till beeps prices nobody can afford."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
