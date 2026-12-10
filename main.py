#!/usr/bin/env python3
"""Entry generator: one deadpan error message for a lost sock.

The dryer ate a sock. The program reports the incident in the driest
possible language, then files the report at /output/entry.txt.
"""

from pathlib import Path

# The entry: a single sentence, exactly as required.
MESSAGE = "Error 0x00000404: Sock not found \u2014 the dryer has claimed another victim and refuses to comment."

DESTINATION = Path("/output/entry.txt")

MAX_BYTES = 180
MAX_WORDS = 25
SENTENCE_ENDERS = (".", "!", "?")
FORBIDDEN = {"\n", "\r", "\t"}  # no control characters of any kind


def _check_is_clean(text: str) -> None:
    """Reject control characters and anything that is not clean UTF-8."""
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(f"control character U+{ord(ch):04X} not allowed")
    text.encode("utf-8")  # raises UnicodeEncodeError on unencodable input


def _check_length(text: str) -> None:
    """Entry must be 1-180 UTF-8 characters and not blank."""
    if not text.strip():
        raise ValueError("entry is blank or whitespace-only")
    n = len(text.encode("utf-8"))
    if n < 1 or n > MAX_BYTES:
        raise ValueError(f"entry is {n} UTF-8 characters, allowed range is 1-180")


def _check_single_sentence(text: str) -> None:
    """Entry must be exactly one sentence of at most 25 words."""
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, maximum is {MAX_WORDS}")
    stripped = text.rstrip()
    if not stripped.endswith(SENTENCE_ENDERS):
        raise ValueError("entry must end with a sentence terminator")
    body = stripped[:-1]
    if any(c in body for c in SENTENCE_ENDERS):
        raise ValueError("entry must contain exactly one sentence")


def validate_entry(text: str) -> None:
    """Run every gate check in order; raise on the first failure."""
    _check_is_clean(text)
    _check_length(text)
    _check_single_sentence(text)


def write_entry() -> Path:
    """Validate the message, then write it deterministically."""
    validate_entry(MESSAGE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    payload = (MESSAGE + "\n").encode("utf-8")
    # Write via a temp file and atomic replace so the output is never partial.
    tmp = DESTINATION.with_suffix(".tmp")
    tmp.write_bytes(payload)
    tmp.replace(DESTINATION)
    # Second validation: read the file back and confirm it is byte-identical
    # to what we intended to write, so a partial or corrupted write is caught.
    if DESTINATION.read_bytes() != payload:
        raise RuntimeError("written entry.txt does not match the validated payload")
    return DESTINATION


def main() -> None:
    out = write_entry()
    words = MESSAGE.split()
    print(f"wrote {out}")
    print(f"utf-8 characters: {len(MESSAGE.encode('utf-8'))}, words: {len(words)}")
    print(MESSAGE)


if __name__ == "__main__":
    main()
