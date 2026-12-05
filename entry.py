#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry line to /output/entry.txt.

The line was drafted, then revised against the judge's brief (see DRAFTS.md):
the pick is gold, grounded in facts checked 5 Dec 2026 — gold ~$3,795/oz with
central banks still buying even after its $5,600 January peak faded, while
Bitcoin halved over the past year as spot-ETF money fled. The line faces
gold's own drawdown and still lands: a store of value must first hold value.
"""

import os

ENTRY = (
    "A year out, gold: central banks buy after its $5,600 peak faded, "
    "while Bitcoin halved in a year as ETFs fled \u2014 holding value comes first."
)

MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, gate is 1-140"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts the file's characters.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
