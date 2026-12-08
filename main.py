#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions 2027 -- Luis's entry.

Writes a single bold prediction line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only, no network, no file reads.
Deterministic: the same bytes on every run.
"""

import os

LINE = (
    "In 2027, an AI white-hat agent will find a $100M smart-contract bug "
    "and return the funds before hackers drain it."
)

assert "\n" not in LINE and "\r" not in LINE, "prediction must be a single line"
assert 1 <= len(LINE) <= 200, "prediction must be 1-200 characters"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
