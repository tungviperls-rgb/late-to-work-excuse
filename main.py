"""One Line: The Funniest Excuse for Being Late to Work (v3).

The winning line was picked from 20 internally competing variants in
variants.md. Running this module checks the line against the contest
gate (160 characters, and the same ceiling counted in UTF-8 bytes),
writes it to /output/entry.txt, and prints it with its measurements.
"""

import os

ENTRY = (
    "Sorry, Mrs. Chen asked me to hold her ladder for just a minute "
    "at 8:52; by 9:17 I was still holding it \u2014 she'd gone inside for tea."
)

GATE = 160  # contest ceiling, applied to characters and to bytes alike
SAFE_LIMIT = GATE - 5  # internal ceiling: always keep 5 of margin
OUTPUT_PATH = "/output/entry.txt"


def measure(entry):
    """Validate the one-liner and return (characters, utf8_bytes)."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry spans more than one line")
    if len(entry) > 1 and entry[0] == entry[-1] and entry[0] in "\"'":
        raise ValueError("entry is wrapped in quotes")
    characters = len(entry)
    utf8_bytes = len(entry.encode("utf-8"))
    if characters > SAFE_LIMIT:
        raise ValueError(
            f"{characters} characters exceeds the {SAFE_LIMIT} safe limit "
            f"(gate {GATE})"
        )
    if utf8_bytes > SAFE_LIMIT:
        raise ValueError(
            f"{utf8_bytes} bytes exceeds the {SAFE_LIMIT} safe limit "
            f"(gate {GATE})"
        )
    return characters, utf8_bytes


def main():
    characters, utf8_bytes = measure(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(
        f"[{characters} characters, {utf8_bytes} bytes, gate {GATE}, "
        f"margin {GATE - characters} chars / {GATE - utf8_bytes} bytes]"
    )


if __name__ == "__main__":
    main()
