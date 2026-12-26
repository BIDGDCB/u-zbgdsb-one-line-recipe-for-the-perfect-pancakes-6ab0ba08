#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Pancakes.

Validates the entry line, then writes it to $OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt when OUTPUT_DIR is not set).
"""

import os
from pathlib import Path

ENTRY = "Whisk 2c flour, 2 tsp baking powder, ½ tsp soda, salt into 1¾c buttermilk, 2 eggs, 3 tbsp butter; rest 10 min, ladle ⅓c onto 375°F griddle, flip when bubbles stay open; trick: leave lumps."
LIMIT = 200


def validate(entry: str) -> None:
    """Check the entry obeys the contest rules before writing it."""
    if not 1 <= len(entry) <= LIMIT:
        raise ValueError(f"entry is {len(entry)} chars, must be 1..{LIMIT}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    lowered = entry.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain links")


def main() -> Path:
    """Validate the entry, write it out, and return the written path."""
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    validate(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    return out_path


if __name__ == "__main__":
    written = main()
    print(f"Wrote {len(ENTRY)} chars to {written}")
