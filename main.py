#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes a single line of programmer comedy to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Python 3 standard library only. No network. Deterministic: the same
line is written on every run.
"""

import os
import sys

# The selected line: a code review epic in one breath -- four hours and
# 213 comments of senior-engineer scrutiny, all spent changing a single
# line of code that turned out not to be code at all.
ENTRY = (
    "The code review took four hours and 213 comments to change "
    "exactly one line of code. The line was a comment"
)

MAX_CHARS = 140


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(ENTRY), MAX_CHARS)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")

    out_target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    out_path = (
        out_target
        if out_target.endswith(".txt")
        else os.path.join(out_target, "entry.txt")
    )
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    # Verify the gate on what was actually written: 1-140 characters of
    # UTF-8 text, not only whitespace, byte-identical to the joke above.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY + "\n":
        raise ValueError("written entry does not match the selected line")
    if not 1 <= len(written.rstrip("\n")) <= MAX_CHARS:
        raise ValueError("written entry fails the 1-140 character gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
