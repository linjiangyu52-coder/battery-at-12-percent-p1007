#!/usr/bin/env python3
"""Battery at 12 Percent — a one-line excuse entry for make.fun.

The battery's excuse, in its own smug voice: it did not run out, it
kept a reserve on purpose, and the reserve is spent on one last
practical kindness with a sting in the final detail.

Writes the single line to /output/entry.txt after checking it against
the harness gate: UTF-8 text of 1 to 140 characters, one line, not
only whitespace.
"""

import os
import sys

TITLE = "It's in Your Other Coat"

LINE = (
    "I died at 12% on purpose: someone had to save enough light "
    "for you to find the charger in your other coat."
)

MAX_CHARS = 140


def check_gate(text):
    """Return a list of gate problems; empty means the line passes."""
    problems = []
    if not text.strip():
        problems.append("line is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"line is {len(text)} characters, over {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        problems.append("line contains a newline; it must be one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("line is not encodable as UTF-8")
    return problems


def output_path():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    problems = check_gate(LINE)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"{TITLE}: wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
