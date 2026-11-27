#!/usr/bin/env python3
"""One Word From Your Ex — entry for make.fun bounty
u-brave-eagle-12-one-word-from-your-ex-cfd97ba2.

Writes exactly one word to /output/entry.txt: the word the entrant's
ex would use to describe them.

Chosen word: "roommate"

Why this word: an ex saying "we were basically roommates" is the
sharpest honest verdict a relationship can get — not a fight, not a
betrayal, just the slow demotion from lover to housemate. It lands
instantly, needs no explanation, and names something millions of
people have lived through.
"""

import os

WORD = "roommate"

OUTPUT_PATH = "/output/entry.txt"


def _check_gate(word: str) -> None:
    """Guard the sealed gate before writing: UTF-8 text, 1-24 chars,
    not only whitespace, exactly one word (no spaces)."""
    if not word or len(word) > 24 or not word.strip():
        raise ValueError("word fails the gate: %r" % word)
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word: %r" % word)


def main() -> None:
    _check_gate(WORD)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    # Write exactly the word, no trailing newline: the gate counts
    # 1-24 characters, and the word alone is 8 characters.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
