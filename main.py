#!/usr/bin/env python3
"""Emit the winning one-line excuse for being late to work.

The bounty caps the entry at one line of 160 characters. This program
keeps a five-unit safety margin on both the character count and the
UTF-8 byte count, prints the line, and writes it as the sole line of
``entry.txt``.

Where the file lands, in order of preference:

1. ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when that variable is set.
2. ``/output/entry.txt`` when ``/output`` exists (the grading layout).
3. ``./entry.txt`` for a plain local run with neither of the above.
"""

import os
import sys
from pathlib import Path

LINE = (
    "A street magician borrowed my watch at 8:38 for one trick; "
    "he gave it back at 9:20, still showing 8:38."
)

GATE = 160
SAFE = 155


def check(line: str) -> tuple[int, int]:
    """Return (characters, bytes), raising ValueError past the cap."""
    if not line or line != line.strip():
        raise ValueError("line is empty or padded with whitespace")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        raise ValueError("line must be a single line without tabs")
    chars = len(line)
    size = len(line.encode("utf-8"))
    if chars > SAFE:
        raise ValueError(f"{chars} characters exceeds the {SAFE} safety cap")
    if size > SAFE:
        raise ValueError(f"{size} bytes exceeds the {SAFE} safety cap")
    return chars, size


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured) / "entry.txt"
    grading_dir = Path("/output")
    if grading_dir.is_dir():
        return grading_dir / "entry.txt"
    return Path.cwd() / "entry.txt"


def main() -> int:
    chars, size = check(LINE)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    target.write_bytes(payload)
    os.chmod(target, 0o644)
    if target.read_bytes() != payload:
        raise RuntimeError(f"read-back mismatch for {target}")

    print(LINE)
    print(f"characters: {chars} (gate {GATE}, safety cap {SAFE})")
    print(f"bytes: {size} (gate {GATE}, safety cap {SAFE})")
    print(f"wrote: {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
