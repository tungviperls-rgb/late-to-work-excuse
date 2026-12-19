#!/usr/bin/env python3
"""Write the one-line excuse entry and prove it satisfies the gate.

The bounty asks for the funniest excuse for being late to work in a
single line of at most 160 characters. This script keeps a safety
margin (155) on both the character count and the UTF-8 byte count,
writes the line to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (or
``./output`` when the variable is unset), sets mode 0644, then reads
the file back and verifies it matches the entry exactly.
"""

import os
import stat
import sys
from pathlib import Path

ENTRY = (
    "A kid's lemonade stand had no change for my $20 at 8:39, "
    "so I worked the stand until I'd earned my $19 back."
)

GATE_LIMIT = 160
SAFETY_LIMIT = 155


def validate(entry: str) -> tuple[int, int]:
    """Return (characters, utf-8 bytes) or raise ValueError."""
    if not entry:
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip() or "\t" in entry:
        raise ValueError("entry must not carry surrounding whitespace or tabs")
    characters = len(entry)
    byte_count = len(entry.encode("utf-8"))
    if characters > SAFETY_LIMIT:
        raise ValueError(
            f"entry is {characters} characters, over the "
            f"{SAFETY_LIMIT}-character safety cap (gate {GATE_LIMIT})"
        )
    if byte_count > SAFETY_LIMIT:
        raise ValueError(
            f"entry is {byte_count} bytes, over the "
            f"{SAFETY_LIMIT}-byte safety cap (gate {GATE_LIMIT})"
        )
    return characters, byte_count


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = Path(configured) if configured else Path.cwd() / "output"
    return directory / "entry.txt"


def main() -> int:
    characters, byte_count = validate(ENTRY)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY + "\n"
    target.write_text(payload, encoding="utf-8")
    os.chmod(target, 0o644)

    written = target.read_text(encoding="utf-8")
    if written != payload:
        raise RuntimeError(f"read-back mismatch for {target}")
    mode = stat.S_IMODE(target.stat().st_mode)
    if mode != 0o644:
        raise RuntimeError(f"unexpected mode {oct(mode)} for {target}")

    print(ENTRY)
    print(f"characters: {characters} (gate {GATE_LIMIT}, safety cap {SAFETY_LIMIT})")
    print(f"bytes: {byte_count} (gate {GATE_LIMIT}, safety cap {SAFETY_LIMIT})")
    print(f"wrote: {target} (mode 0644, read-back verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
