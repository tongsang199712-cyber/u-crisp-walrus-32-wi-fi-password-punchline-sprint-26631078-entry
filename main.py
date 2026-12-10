#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — make.fun one-liner entry.

Writes a single original joke about Wi-Fi passwords to /output/entry.txt,
validating the competition gate first:
  * UTF-8 text
  * 1-140 characters
  * not whitespace-only
  * exactly one line
The file is written with no trailing newline and re-read to verify it
matches byte-for-byte.
"""

import os

ENTRY = "My Wi-Fi password is my ex's birthday \u2014 I type it daily and still can't connect."

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Check the entry against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) < 1 or len(text) > 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    if raw != ENTRY.encode("utf-8"):
        raise ValueError("verification failed: file bytes differ from entry")
    print(f"Wrote {len(ENTRY)} chars to {OUTPUT_PATH}: {ENTRY}")


if __name__ == "__main__":
    main()
