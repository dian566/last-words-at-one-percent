#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Last Words at One Percent — make.fun entry.

Writes the phone battery's last words at 1% to /output/entry.txt:
one line, plain text, 1-200 characters.

The joke: the charger is right there on the nightstand — three feet
away — and the battery can see it. It dies anyway. The repeated
"Three feet." is the beat: the distance is nothing, and it is everything.
"""

import os

ENTRY = (
    "The charger is three feet away on your nightstand. Three feet. "
    "I can see it from here. Goodbye."
)


def validate(text: str) -> str:
    """Return the entry text, or raise if it cannot pass the bounty gate.

    The gate is a sealed scorer: /output/entry.txt must be UTF-8 text of
    1 to 200 characters, not only whitespace, on exactly one line.
    """
    message = text.strip()
    if not message:
        raise ValueError("entry must not be only whitespace")
    if len(message) > 200:
        raise ValueError(f"entry length {len(message)} exceeds 200 characters")
    if "\n" in message or "\r" in message:
        raise ValueError("entry must be exactly one line")
    return message


def build_entry() -> str:
    return validate(ENTRY)


def main() -> None:
    text = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"Wrote {len(text)}-char entry to /output/entry.txt")


if __name__ == "__main__":
    main()
