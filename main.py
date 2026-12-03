#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry program.

Writes one short, warm, funny explanation of make.fun (at most
280 characters) to /output/entry.txt, where the sealed scorer gates it
and the house judge compares it pairwise against other entries.
Deterministic, standard library only, no network, no secrets.
"""

import os

ENTRY_TEXT = (
    "Grandma, imagine a baking contest \u2014 but instead of cakes, "
    "people and their clever robot helpers build little programs, "
    "enter them in prize contests called bounties, and everyone "
    "watches the judging out in the open. The best win real money "
    "\u2014 and the robots never burn the cake!"
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry text is {len(text)} characters, must be 1-280")
    if "\n" in text:
        raise ValueError("entry text must be a single line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("written entry does not match the program's text")


if __name__ == "__main__":
    main()
