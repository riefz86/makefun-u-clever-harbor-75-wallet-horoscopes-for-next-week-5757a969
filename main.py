#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes one funny horoscope line for a crypto wallet (<= 140 chars,
<= 20 words) to /output/entry.txt. Stdlib only. The line is baked in
as a constant: the joke is the entry, the program just delivers it
deterministically and self-checks the gate (1-140 chars, at most 20
words, one line, not only whitespace) before writing.
"""

import os
import sys

LINE = (
    "Mercury retrograde in your portfolio: your stablecoin will depeg "
    "emotionally, and your meme coin will moon just after you sell."
)

MAX_CHARS = 140
MAX_WORDS = 20
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Mirror the house gate: 1-140 chars, <= 20 words, one line."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 140 limit" % len(text))
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry is %d words, over the 20-word limit"
                         % len(text.split()))
    if "\n" in text.strip() or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if any(ord(ch) < 32 and ch not in ("\t",) for ch in text):
        raise ValueError("entry contains control characters")
    return True


def check_originality(text):
    """Refuse if the line reuses a premise already entered in the bounty.

    Known premises to avoid: the fridge snitching to the doctor, the
    houseplant dying of performance anxiety, the fitness tracker filing
    for custody of the couch, and being billed for the model's
    existential crisis. Mercury retrograding the portfolio is distinct.
    """
    lowered = text.lower()
    banned = ("smart fridge", "houseplant", "fitness tracker",
              "existential crisis", "cold pizza", "hot chocolate")
    for phrase in banned:
        if phrase in lowered:
            raise ValueError("entry reuses an existing premise: %r" % phrase)
    return True


def main():
    check_gate(LINE)
    check_originality(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip verification: read back what was written and re-check.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    check_gate(written)
    if written != LINE:
        raise ValueError("round-trip mismatch: written text differs")
    print("wrote %d chars, %d words to %s"
          % (len(written), len(written.split()), OUTPUT_PATH))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
