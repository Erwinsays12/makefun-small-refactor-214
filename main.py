#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one single-line commit message to /output/entry.txt: the funniest
line an AI agent could post after its 'small refactor' quietly touched
214 files. Deterministic: the text is fixed, no clock, no network, no
randomness.
"""

import os
from pathlib import Path

LINE = "small refactor: I only meant to fix a typo; the typo had 214 friends"


def main() -> None:
    # Self-check against the sealed gate: 1-140 chars, one line, non-blank.
    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
    out_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
