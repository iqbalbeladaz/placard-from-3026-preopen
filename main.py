#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists
— make.fun bounty entry.

Writes one museum wall card to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same bytes on every run, no input, no randomness, no
network. Standard library only.

The placard: a 2026 rice cooker, filed by a year-3026 gallery as an
artifact. The humour is the curator's flat misreading all the way down:
a lidded electric pot that did one job — boil rice at the press of a
single button — and then held it at serving temperature for the rest of
the day, every day, in millions of kitchens. It is true (the keep-warm
switch really did stay on for hours; the cooker really was thanked by
no one) and absurd (a humble kitchen pot displayed as a relic, its
lifelong unpaid duty recorded with curatorial solemnity). It reads like
a real museum label (catalogue opening, model number, date, material
and function, deadpan, one sentence, no throat clearing), lands on the
first read, and the punchline — "thanked by no one" — is the last
clause, with nothing after it. The line is 232 characters: comfortably
inside the 1-280 gate, short enough to read like a label rather than a
paragraph.
"""

import os
from pathlib import Path

ENTRY = (
    "Rice Cooker, Model RC-18, dated 2026: a lidded electric pot that "
    "boiled rice at the press of a single button and held it at serving "
    "temperature for the rest of the day, a duty performed in millions "
    "of kitchens and thanked by no one."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
# not only white space, and a single sentence — the bounty is a
# one-sentence museum wall card. Refuse to write anything that would
# fail it. Exactly one period (the sentence's own full stop) is the
# cheapest honest single-sentence check: the text uses no abbreviations
# such as "c." that would smuggle in a second one.
assert 1 <= len(ENTRY.strip()) <= 280, "entry must be 1-280 characters"
assert ENTRY.strip(), "entry must not be only white space"
assert ENTRY.strip().count(".") == 1, "entry must be a single sentence"


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
