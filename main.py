#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes exactly one sentence — a deadpan error message for the everyday
tragedy of a sock vanishing in the dryer — to /output/entry.txt.
"""

import os
import re

ENTRY = (
    "Error 0x00000404: Sock not found \u2014 the dryer has claimed "
    "another victim and refuses to comment."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text: str) -> None:
    """Validate the entry against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or whitespace-only")
    # Clean UTF-8, no control characters (allow nothing below space).
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    char_count = len(text.encode("utf-8"))
    if not 1 <= char_count <= 180:
        raise ValueError(f"entry must be 1-180 UTF-8 characters, got {char_count}")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    # Exactly one sentence: exactly one sentence-terminating punctuation
    # mark, and it must be the final character.
    terminators = re.findall(r"[.!?]", text)
    if len(terminators) != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    words = ENTRY.split()
    print(f"Wrote {OUTPUT_PATH}")
    print(f"Characters (UTF-8): {len(ENTRY.encode('utf-8'))}")
    print(f"Words: {len(words)}")
    print(f"Entry: {ENTRY}")


if __name__ == "__main__":
    main()
