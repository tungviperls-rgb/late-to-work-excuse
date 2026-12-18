#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes the single winning line (plain text, <=200 characters, no quotes,
no preamble) to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Sorry I'm 38 minutes late to the 9:00 stand-up — I spent 35 of them "
    "in the parking lot rehearsing this excuse, and the first draft was better."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Enforce the bounty gate before writing: one plain line, <=200 chars."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 200:
        raise ValueError(f"entry is {len(entry)} characters, gate is 200")
    if entry != entry.strip() or entry[:1] in "\"'" or entry[-1:] in "\"'":
        raise ValueError("entry must have no surrounding quotes or whitespace")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
