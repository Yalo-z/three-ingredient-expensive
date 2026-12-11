#!/usr/bin/env python3
"""Write the one-line entry for the make.fun 3-ingredient recipe bounty."""

import os
from pathlib import Path

ENTRY = (
    "2 eggs, 1 bowl day-old rice, a handful of frozen peas: crackle the "
    "rice in a smoking pan, scramble egg at the edge, peas last — "
    "restraint tastes expensive."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
