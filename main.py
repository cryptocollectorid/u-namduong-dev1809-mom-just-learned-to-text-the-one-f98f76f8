#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner.

Writes a single original mom-text one-liner to /output/entry.txt
(or to the path in the ENTRY_OUTPUT_PATH environment variable).

The joke is built in three beats, all in one message:
  1. a note clearly meant for one kid only,
  2. a brutally specific opinion of the brother's girlfriend,
  3. the instant, all-caps pivot to sweetness when Mom realises
     this is the family group chat -- signed, of course, "-MOM".
"""

import os
import sys
from pathlib import Path

# The entry: one line, at most 120 characters. The caps, the double
# exclamation marks and the signature are deliberate mom-text styling,
# so validation below checks shape (length / single line), not tone.
ENTRY = (
    "FOR YOUR SISTER ONLY: your brother's girlfriend looks like a "
    "haunted doll. HI SWEETIE, SO LOVELY TO MEET YOU!! -MOM"
)

MAX_CHARS = 120
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError unless *line* is a legal one-line entry."""
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        # Padding would waste characters from the 120-char budget and
        # could make the written file differ from the intended line.
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )
    # Must round-trip as UTF-8, as the gate reads the file as UTF-8.
    line.encode("utf-8")


def main() -> int:
    """Validate the line, write it out, then read it back to verify."""
    validate(ENTRY)

    output_path = Path(os.environ.get("ENTRY_OUTPUT_PATH", DEFAULT_OUTPUT))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")

    # Read-back verification: what landed on disk must match exactly.
    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError(
            f"read-back mismatch: wrote {ENTRY!r}, read {written!r}"
        )
    validate(written)

    print(f"{written} ({len(written)} chars -> {output_path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
