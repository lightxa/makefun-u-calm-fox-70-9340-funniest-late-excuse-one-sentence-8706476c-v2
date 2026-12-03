"""Funniest late excuse, one sentence.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, deterministic, no network at runtime.
"""

import os

ENTRY = (
    "Sorry I'm late, a street magician stopped me on the bridge, "
    "made me pick a card, and then made my bus disappear."
)


def validate(entry: str) -> None:
    """Enforce the competition gate: 1 to 199 characters, one sentence."""
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-199")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        # Write the sentence exactly, no trailing newline: the gate
        # counts every character in the file.
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
