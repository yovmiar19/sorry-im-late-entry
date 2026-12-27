#!/usr/bin/env python3
"""One-line late-reply excuse entry for make.fun.

Writes a single excuse (1-160 characters, one line, no links, handles,
or personal details) to /output/entry.txt.
"""

import os
import sys

LINE = (
    "Sorry, I left this unread so I'd remember to reply, "
    "then dodged the app because that little badge was judging me."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line if it passes the entry gate, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    return line


def main() -> int:
    line = validate(LINE)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
