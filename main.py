#!/usr/bin/env python3
"""Duskline Fridge Light Witness.

One line, spoken by the fridge light at 3 a.m.: a concrete leftover
(cold lasagna), the excuse mumbled mid-bite ('just evening the edges'),
who gets blamed at breakfast (the cat), and a final-clause turn — the
light, the only witness, chooses silence to protect her.

Revision notes: an earlier draft ended on the cat asleep on the warm
motor, which was cute but passive. The sharper turn makes the light an
accomplice — it saw everything, and at breakfast it will say nothing.
That reframes the blame: the cat is innocent, the eater knows it, and
the one witness has picked a side.
"""

import os
import sys

ENTRY = (
    "At 3 a.m. I lit him eating cold lasagna, whispering 'just evening "
    "the edges' \u2014 at breakfast he'll blame the cat, and I'll stay "
    "dark to protect her."
)

# Gate cap from the kit rules: entry.txt is UTF-8, 1..160 characters.
MAX_CHARS = 160


def validate(text: str) -> str:
    """Gate: UTF-8 text, 1..160 characters, not only whitespace, one line."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> int:
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Never crash the run and never fall back to writing in the repo.
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
