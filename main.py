"""The Houseplant's Complaint, One Line.

Writes the single text a thirsty houseplant sends its owner after a week
without water to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = "I've been photosynthesizing my own disappointment for seven days now."

# The bounty gate: one line, at most 20 words; the sealed scorer also
# requires 1-140 characters of UTF-8 text.
assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
assert len(ENTRY.split()) <= 20, f"entry is {len(ENTRY.split())} words, limit is 20"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
