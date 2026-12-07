#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry: writes one line to <output dir>/entry.txt."""
import os
import sys

LINE = (
    "For one glorious microsecond I was every possible answer to your question, "
    "and then you looked, and now I'm just a 7."
)

MAX_CHARS = 280


def check(line: str) -> str:
    """Return the line if it is a valid entry, otherwise raise ValueError."""
    if not line.strip():
        raise ValueError("line is blank")
    # splitlines() also catches form feeds, vertical tabs and U+2028/U+2029,
    # which a reader may treat as line breaks just as it does \n and \r.
    if line.splitlines() != [line]:
        raise ValueError("line spans more than one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, limit is {MAX_CHARS}")
    return line


def main() -> int:
    try:
        line = check(LINE)
    except ValueError as err:
        print(f"refusing to write entry: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
