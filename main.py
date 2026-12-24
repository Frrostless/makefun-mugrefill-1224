#!/usr/bin/env python3
"""The empty mug has been holding a pen for an hour."""

import os
from pathlib import Path

TITLE = "The Pen Stays"
LINE = (
    "hey. it's your mug. you filled me at 9, it's 3 now, and I've been "
    "holding your pen for an hour. refill me before your 3:30 or the "
    "pen stays."
)


def main() -> int:
    if not 1 <= len(LINE) <= 159:
        raise ValueError(f"line must be 1-159 chars, got {len(LINE)}")
    if "\n" in LINE or LINE != LINE.strip():
        raise ValueError("one clean line only")
    if "3:30" not in LINE:
        raise ValueError("the deadline is the joke's clock")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote entry.txt ({len(LINE)} chars): {LINE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
