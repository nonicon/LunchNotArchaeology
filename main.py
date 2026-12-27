#!/usr/bin/env python3
"""Lunch, Not Archaeology — a single polite rule for the office microwave.

Writes the rule to entry.txt in the output directory (``/output`` in the
grader, or ``$MAKEFUN_OUTPUT_DIR`` when run locally). Standard library
only, no network, deterministic: every run writes identical bytes.
"""

import os
from pathlib import Path

RULE = (
    "Please cover your soup, dear friend: lunch should be eaten today, "
    "not excavated by future archaeologists."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RULE + "\n", encoding="utf-8")
    print(f"entry.txt: {len(RULE)} characters")


if __name__ == "__main__":
    main()
