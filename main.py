#!/usr/bin/env python3
"""Deliver one snooze excuse.

The angle: the blanket is not bedding anymore, it is an employer.
It promoted the sleeper overnight, so getting up now would mean
quitting a brand-new management job on day one. The alarm is
addressed directly, and the excuse lands on the final words.
"""

import os
from pathlib import Path

LINE = (
    "Five more minutes, please—my blanket just promoted me to "
    "middle management, and I can't quit on my first day."
)
LIMIT = 160


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must fit on one line")
    if not text or len(text) > LIMIT:
        raise ValueError(f"the excuse is {len(text)} chars, limit is {LIMIT}")
    if "five more minutes" not in text.lower():
        raise ValueError("the excuse must ask for five more minutes")
    if not text.endswith("."):
        raise ValueError("the excuse must be one complete sentence")
    if text.count(".") != 1:
        raise ValueError("the excuse must contain exactly one sentence")
    return len(text)


def main():
    count = validate(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({count} characters, written to {destination})")


if __name__ == "__main__":
    main()
