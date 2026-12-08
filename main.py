#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes the houseplant's one-line review to /output/entry.txt.
"""

import os

ENTRY = (
    "Two stars: the windowsill is lovely, but I've survived six months "
    "on hope, dust, and one splash of water whenever guests come over."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify: the file must match the entry exactly and
    # stay within the kit's gate of 1-199 characters.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the entry text"
    assert 1 <= len(written) <= 199, "entry.txt outside the 1-199 char gate"
    print(ENTRY)


if __name__ == "__main__":
    main()
