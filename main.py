#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call (make.fun, fee $0).

Writes one exact BTC/USD closing-price call for Sunday, December 13, 2026
to /output/entry.txt: a single English sentence of at most 160 characters,
with one specific catalyst and no hedging. Standard library only.
"""

import os
import re

LINE = (
    "BTC closes Sunday, December 13 at $48,420: Friday's spot-ETF inflow "
    "bids meet a thin weekend book, squeeze late shorts through $47,500, "
    "and no dip survives."
)
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be exactly one sentence ending in '.'")
    if "\n" in line or line != line.strip():
        raise ValueError("line must contain no newline or edge whitespace")
    if not line.isascii():
        raise ValueError("line must be plain ASCII English")
    if not re.search(r"December 13 at \$\d{2},\d{3}\b", line):
        raise ValueError("line must name December 13 and an exact dollar close")
    for catalyst in ("spot-ETF inflow", "weekend book", "squeeze"):
        if catalyst not in line:
            raise ValueError(f"line is missing its catalyst: {catalyst}")
    hedges = ("maybe", "could", "might", "possibly", "perhaps", "if ")
    lowered = line.lower()
    for hedge in hedges:
        if hedge in lowered:
            raise ValueError(f"line must not hedge: found {hedge!r}")


def main():
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("output bytes differ from the line (trailing newline?)")
    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH}: {LINE}")


if __name__ == "__main__":
    main()
