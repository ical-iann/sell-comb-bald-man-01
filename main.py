#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

Writes a single sales line (<=199 chars) to /output/entry.txt.
Deterministic: no input, no network, no randomness — the same bytes
on every run.

The line sells an absurd product to the person who needs it least:
sunscreen to a vampire. It reads like a real offer (thing, price,
reason to act) played dead straight, with the laugh landing in the
last few words.
"""

import os

LINE = (
    "Sunscreen SPF 5000 for vampires \u2014 $14.99, because death by "
    "sunlight isn't covered by your coffin warranty."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
