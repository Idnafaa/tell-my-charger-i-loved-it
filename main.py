#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Tell My Charger I Loved It — last words at three percent.

A dying phone spends its final sentence on two messages: a fond
farewell to its charger, and a smug note that the 2 a.m. text to
the ex, drafted but never sent, is dying with it. The owner is
saved from themselves and told so.
"""

import os

MAX_CHARS = 140
BATTERY = "3%"

FAREWELLS = (
    "tell my charger I loved it",
    "tell your ex the 2 a.m. text you drafted died with me",
)
SIGN_OFF = "you're welcome"


def last_words():
    """Build the one sentence the phone gets to say."""
    messages = ", and ".join(FAREWELLS)
    return f"At {BATTERY}, {messages} \u2014 {SIGN_OFF}."


def guard(sentence):
    """One sentence, on subject, inside the 140-character gate."""
    if BATTERY not in sentence or "charger" not in sentence:
        raise ValueError("the phone forgot why it is dying")
    if "\n" in sentence or not 1 <= len(sentence) <= MAX_CHARS:
        raise ValueError(f"last words run long at {len(sentence)} chars")
    return sentence


def destination():
    """Resolve where entry.txt belongs for this run."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(name)
        if folder:
            return folder
    return "/output"


def main():
    folder = destination()
    os.makedirs(folder, exist_ok=True)
    sentence = guard(last_words())
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(sentence + "\n")
    print(f"wrote entry.txt ({len(sentence)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
