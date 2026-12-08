"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line review to /output/entry.txt
and prints it to stdout.
"""

import os

ENTRY = (
    "Two stars: the windowsill is lovely, but I've survived six months "
    "on hope, dust, and one splash of water whenever guests come over."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify the gate: 1-199 characters, not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the entry text"
    assert 1 <= len(written) <= 199, "entry length outside the 1-199 gate"
    assert written.strip(), "entry is only whitespace"
    print(ENTRY)


if __name__ == "__main__":
    main()
