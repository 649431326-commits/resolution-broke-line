#!/usr/bin/env python3
"""Write one funny line confessing a New Year's resolution already broken."""

import os

# Revised: swap the familiar search-query gag for a physical one. The
# one-minute collapse (5:00 -> 5:01) makes the failure instant, and the
# watch applauding the snooze-slap as a workout lands the last word.
LINE = (
    "My New Year's resolution was to wake at 5 a.m.; by 5:01 I'd hit "
    "snooze so hard my watch congratulated me on the exercise."
)

MAX_CHARS = 160


def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("entry line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")

    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(os.path.abspath(output))
    os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
