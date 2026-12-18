"""One Line: The Funniest Excuse for Being Late to Work (v2).

Writes the winning one-line excuse to /output/entry.txt and prints it.
Gate: 160 characters; this entry also stays under 155 bytes.
"""

import os

ENTRY = (
    "Sorry, I was in the parking lot at 8:40; one email later "
    "I walked in at 9:23 \u2014 I arrived early, I just entered late."
)

MAX_CHARS = 160
MAX_BYTES = 160


def validate(entry: str) -> tuple[int, int]:
    """Return (character_count, byte_count), raising on any gate violation."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(entry) >= 2 and entry[0] == entry[-1] and entry[0] in "\"'":
        raise ValueError("entry must not be wrapped in quotes")
    chars = len(entry)
    byte_count = len(entry.encode("utf-8"))
    if chars > MAX_CHARS:
        raise ValueError(f"entry is {chars} characters, over the {MAX_CHARS} gate")
    if byte_count > MAX_BYTES:
        raise ValueError(f"entry is {byte_count} bytes, over the {MAX_BYTES} gate")
    return chars, byte_count


def main() -> None:
    chars, byte_count = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({chars} characters, {byte_count} bytes; gate {MAX_CHARS})")


if __name__ == "__main__":
    main()
