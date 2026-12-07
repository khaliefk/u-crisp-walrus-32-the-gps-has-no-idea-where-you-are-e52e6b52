#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

Writes one line in the voice of a GPS unit speaking to a lost driver.
Standard library only, deterministic: every run writes the same bytes.
"""

import os

# The unit announces arrival in its usual calm voice, admits the house
# belongs to someone else, then cheerfully tells the driver to wave at
# the family in the window and walk in like he lives there. The laugh
# sits in that gap: a lost driver, a confident machine, and a social
# instruction no navigation unit should give.
ENTRY = (
    "You have arrived at your destination. This is someone else's "
    "house, but wave at the family in the window and walk in like "
    "you live here."
)

PRIMARY_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join(os.getcwd(), "entry.txt")
MAX_CHARS = 200


def validate_entry(text):
    """Check the entry against the gate: UTF-8 text, 1 to 200 chars."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1 to 200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    return text


def write_entry(text):
    """Write to /output/entry.txt, falling back to ./entry.txt."""
    try:
        os.makedirs(os.path.dirname(PRIMARY_PATH), exist_ok=True)
        with open(PRIMARY_PATH, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        return PRIMARY_PATH
    except OSError:
        with open(FALLBACK_PATH, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        return FALLBACK_PATH


def main():
    text = validate_entry(ENTRY)
    path = write_entry(text)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("read-back mismatch: file does not hold the entry")
    if len(written.encode("utf-8")) != len(text.encode("utf-8")):
        raise ValueError("read-back mismatch: file byte length differs")
    print(path)
    print(text)
    print("%d characters" % len(text))


if __name__ == "__main__":
    main()
