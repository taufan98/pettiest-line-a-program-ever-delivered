#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line -- the pettiest thing a piece of software has ever done
to a person -- to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt). Deterministic: no network, no randomness, no input.
"""

import os

LINE = "My fitness tracker congratulated me on 10,000 steps while I was asleep in bed."

# The sealed scorer's gate: UTF-8 text, 1-140 characters, not only whitespace.
MAX_CHARS = 140


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line.strip():
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
