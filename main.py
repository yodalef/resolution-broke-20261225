#!/usr/bin/env python3
"""Writes the one-line entry for 'The Resolution I Already Broke'."""

import os
from pathlib import Path

ENTRY = (
    "My resolution was to quit arguing with strangers online; four minutes "
    "into the year I was three paragraphs in, defending a lighthouse "
    "keeper who died in 1911."
)
LIMIT = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
