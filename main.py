#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line.

The pillow speaks in its own defence for making its owner late.
Gate: 1-160 characters, one line.
"""

import os
from pathlib import Path

LINE = (
    "You squeezed my stuffing flat until 6:58, then asked me to testify "
    "against the cat who promised me your side of the bed."
)
MAX_CHARS = 160


def validate(text: str) -> int:
    count = len(text)
    if not text.strip():
        raise ValueError("the pillow has nothing to say")
    if count > MAX_CHARS:
        raise ValueError(f"{count} chars exceeds the {MAX_CHARS} gate")
    if "\n" in text:
        raise ValueError("alibi must stay on one line")
    return count


def main() -> None:
    count = validate(LINE)
    destination = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    entry_file = destination / "entry.txt"
    entry_file.write_text(LINE, encoding="utf-8")
    if entry_file.read_text(encoding="utf-8") != LINE:
        raise RuntimeError("written alibi differs from the intended line")
    print(f"entry.txt written ({count} chars, {len(LINE.split())} words)")
    print(LINE)


if __name__ == "__main__":
    main()
