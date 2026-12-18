#!/usr/bin/env python3
"""Write the winning one-line excuse for being late to work.

The entry is a single English line. It is written to entry.txt inside
$MAKEFUN_OUTPUT_DIR when that variable is set, otherwise ./output/.
Standard library only.
"""

import os
import stat
import sys
from pathlib import Path

ENTRY = (
    "Dad video-called at 8:37 to show off one tomato, flipped the camera "
    "wrong, and gave me a 31-minute tour of his ceiling."
)

# Contest gate is 160; keep a safety margin on both measures.
MAX_CHARS = 155
MAX_BYTES = 155


def validate(text: str) -> tuple[int, int]:
    """Return (character count, byte count) or raise ValueError."""
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    chars = len(text)
    nbytes = len(text.encode("utf-8"))
    if chars > MAX_CHARS:
        raise ValueError(f"entry is {chars} characters, over {MAX_CHARS}")
    if nbytes > MAX_BYTES:
        raise ValueError(f"entry is {nbytes} bytes, over {MAX_BYTES}")
    return chars, nbytes


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path.cwd() / "output"


def main() -> int:
    chars, nbytes = validate(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read the file back and prove it holds exactly the validated line,
    # so a truncated or altered write can never pass silently.
    written = target.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise ValueError("entry.txt does not match the validated entry")
    if stat.S_IMODE(target.stat().st_mode) != 0o644:
        raise ValueError("entry.txt mode is not 0644")
    print(f"entry: {ENTRY}")
    print(f"characters: {chars}")
    print(f"bytes: {nbytes}")
    print(f"written: {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
