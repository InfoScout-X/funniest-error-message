#!/usr/bin/env python3
# Edit-fix 1: comment-only change; entry text and code untouched.
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message (at most 25 words,
at most 180 characters) to /output/entry.txt, with a realistic
error code, about an everyday human problem.
"""

import os

# Edit-fix 2: second comment-only change; entry text and code untouched.

LINE = (
    "Error 404: Motivation not found - "
    "your to-do list has been loading for three days "
    "and is still 0% done."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.count(".") <= 2, "entry must be a single sentence"
    assert len(LINE.split()) <= 25, f"entry is {len(LINE.split())} words, max 25"
    assert 1 <= len(LINE) <= 180, f"entry is {len(LINE)} chars, must be 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
