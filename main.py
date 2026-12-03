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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
