#!/usr/bin/env python3
"""Blurted Excuse — make.fun bounty entry.

The excuse a developer blurts out in the first second after deleting
the production database. The program writes exactly that one line to
/output/entry.txt. Same bytes on every run; Python 3.13, stdlib only.
"""

import os
import sys

# The line. The joke turns on "prod" being read as "probably staging":
# a real blurt, a real command, and the exact wrong assumption.
EXCUSE = (
    "In my defence, it said DROP DATABASE prod \u2014 and I assumed "
    "prod was short for 'probably staging'."
)

MAX_CHARS = 140


def gate_check(line: str) -> None:
    """Fail loudly instead of shipping a line the sealed gate rejects."""
    if not line.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"excuse is {len(line)} chars, over the {MAX_CHARS} cap"
        )


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    gate_check(EXCUSE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    # Prove the write round-trips: what the grader reads must be
    # byte-for-byte the line we just validated, trailing newline included.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != EXCUSE + "\n":
        raise ValueError("entry.txt does not match the validated line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
