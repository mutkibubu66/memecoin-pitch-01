#!/usr/bin/env python3
"""One-Line Memecoin Pitch: SOCK ($SOCK).

Writes one line pitching an invented memecoin to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR).

Pure Python 3.13 standard library only: no network, no third-party
packages. Deterministic: the same line, byte for byte, on every run.
"""

import os
import sys

# The pitch: a memecoin for the sock your dryer eats. Mundane,
# universally relatable loss, pitched deadpan as deflationary
# tokenomics — the supply only ever shrinks, and holders call that
# deflation. 150 characters, one sentence.
LINE = (
    "SOCK ($SOCK) is the first memecoin where every transaction loses "
    "one sock in the dryer, so the supply only ever shrinks and "
    "holders call it deflation."
)

MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"
# The coin's name must appear in the line itself: the judge weighs
# whether the name and the pitch belong together.
COIN_NAME = "SOCK"


def validate_line(line: str) -> str:
    """Enforce the competition gate: one non-blank line, 1-160 chars."""
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if COIN_NAME not in line:
        raise ValueError(f"line must name the coin ({COIN_NAME})")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, gate is 1-{MAX_CHARS}"
        )
    return line


def write_entry(line: str, out_dir: str) -> str:
    """Write the validated line and read it back to prove it landed."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError(f"read-back mismatch in {out_path}")
    return out_path


def main() -> int:
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = write_entry(line, out_dir)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
