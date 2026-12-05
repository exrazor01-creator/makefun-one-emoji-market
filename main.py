#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

The market today (6 Dec 2026): Bitcoin crashed to a low of $41,947 on
4 Dec, closing -13.98% on the day, its first trip below $41,000 since
January 2024, with $3.5-3.9B of leveraged positions liquidated in 24h
and the Crypto Fear & Greed Index collapsed to 2. One word for that
kind of day: bloodbath.

The entry is a single emoji, nothing else: no words, no whitespace,
no newline. This program validates that before and after writing, so
a stray character can never slip into /output/entry.txt.
"""

import os
import unicodedata

EMOJI = "\U0001fa78"  # 🩸 drop of blood — a bloodbath day

OUTPUT_PATH = "/output/entry.txt"


def is_single_emoji(text: str) -> bool:
    """True only for exactly one emoji character and nothing else."""
    if len(text) != 1:
        return False
    char = text[0]
    # Emoji live in the Symbol, other (So) category; reject letters,
    # digits, punctuation, spaces and control characters outright.
    return unicodedata.category(char) == "So"


def main() -> None:
    if not is_single_emoji(EMOJI):
        raise ValueError("entry is not exactly one emoji: %r" % EMOJI)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EMOJI)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != EMOJI:
        raise ValueError("entry.txt does not hold exactly the emoji")


if __name__ == "__main__":
    main()
