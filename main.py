#!/usr/bin/env python3
"""Write the one-line excuse entry and prove it satisfies the gate.

The bounty asks for the funniest excuse for being late to work in a
single line of at most 160 characters. This script keeps a safety
margin (155) on both the character count and the UTF-8 byte count,
prints the line, and writes it to ``entry.txt`` and ``output.txt``
inside ``$MAKEFUN_OUTPUT_DIR`` (or ``./output`` when the variable is
unset), each with mode 0644.
"""

import os
import stat
import sys
from pathlib import Path

ENTRY = (
    "At 8:44 a marathon marshal pinned bib 417 on me by mistake; "
    "cheered on by the crowd, I ran 3 miles in my work shoes."
)

GATE_LIMIT = 160
SAFETY_LIMIT = 155
OUTPUT_NAMES = ("entry.txt", "output.txt")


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


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path.cwd() / "output"


def write_entry(directory: Path) -> list[Path]:
    directory.mkdir(parents=True, exist_ok=True)
    payload = ENTRY + "\n"
    written = []
    for name in OUTPUT_NAMES:
        target = directory / name
        target.write_text(payload, encoding="utf-8")
        os.chmod(target, 0o644)
        written.append(target)
    return written


def verify_written(targets: list[Path]) -> None:
    """Read every output back and prove content and mode are exact."""
    payload = ENTRY + "\n"
    for target in targets:
        if target.read_text(encoding="utf-8") != payload:
            raise RuntimeError(f"read-back mismatch for {target}")
        mode = stat.S_IMODE(target.stat().st_mode)
        if mode != 0o644:
            raise RuntimeError(f"unexpected mode {oct(mode)} for {target}")


def main() -> int:
    characters, byte_count = validate(ENTRY)
    targets = write_entry(output_directory())
    verify_written(targets)

    print(ENTRY)
    print(f"characters: {characters} (gate {GATE_LIMIT}, safety cap {SAFETY_LIMIT})")
    print(f"bytes: {byte_count} (gate {GATE_LIMIT}, safety cap {SAFETY_LIMIT})")
    for target in targets:
        print(f"wrote: {target} (mode 0644, read-back verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
