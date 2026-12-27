#!/usr/bin/env python3
"""One-line late-reply excuse entry for make.fun.

The entry is a single excuse: one line, 1-160 characters, with no links,
handles, or personal details. Running this module validates the line and
writes it, followed by a trailing newline, to /output/entry.txt; the same
line is also printed to stdout so a run can be checked at a glance.
"""

import os
import sys

LINE = (
    "Sorry, I left this unread so I'd remember to reply, "
    "then dodged the app because that little badge was judging me."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(line: str) -> str:
    """Return the line if it passes the entry gate, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated line plus a trailing newline to ``path``."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main() -> int:
    """Validate the entry, write it out, echo it, and report success."""
    line = validate(LINE)
    write_entry(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
