#!/usr/bin/env python3
"""Write the one-line late-to-work excuse entry.

The entry is a single ASCII line, validated against an internal safe limit
of 155 characters and 155 bytes (the bounty gate is 160 characters), then
written deterministically to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to
./output/entry.txt when the variable is unset.
"""

import os
import stat
import sys
from pathlib import Path

ENTRY = (
    "Sorry, at 8:39 I fished a bride's veil from a puddle; "
    "by 9:10 I was in 40 wedding photos, holding her bouquet."
)
SAFE_LIMIT = 155


def validate(entry: str) -> tuple[int, int]:
    """Return (characters, bytes), raising ValueError if the line is unsafe."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no surrounding space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry[0] in "\"'" and entry[-1] == entry[0]:
        raise ValueError("entry must not be wrapped in quotes")
    characters = len(entry)
    byte_count = len(entry.encode("utf-8"))
    if characters > SAFE_LIMIT or byte_count > SAFE_LIMIT:
        raise ValueError(
            f"entry is {characters} characters / {byte_count} bytes; "
            f"safe limit is {SAFE_LIMIT} on both counts"
        )
    return characters, byte_count


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(configured) if configured else Path.cwd() / "output"
    return directory / "entry.txt"


def main() -> int:
    characters, byte_count = validate(ENTRY)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")
    os.chmod(destination, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)
    print(f"{characters} characters, {byte_count} bytes (safe limit {SAFE_LIMIT})")
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
