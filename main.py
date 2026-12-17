#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line.

One line, spoken by the pillow, defending itself for making its owner
late. The pillow admits the crime but reframes it as collecting rent
for eight hours of drool, being punched into shape, and being flipped
for its cold side — a distinct pillow voice with its own grudges, and
the punchline lands on the last two words.
"""

import os
from pathlib import Path

ENTRY = (
    "Yes, I held you down. Eight hours of drool, punching me into "
    "shape, flipping me for my cold side — I was collecting rent."
)


def main() -> None:
    # Deterministic, stdlib-only, no network: one line, 1-160 chars.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.endswith("collecting rent.")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
