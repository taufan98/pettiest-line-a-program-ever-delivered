#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line -- the pettiest thing a piece of software has ever done
to a person -- to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt). Deterministic: no network, no randomness, no input.
"""

import os

LINE = "My fitness tracker congratulated me on 10,000 steps while I was asleep in bed."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
