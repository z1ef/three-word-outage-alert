#!/usr/bin/env python3
"""Write the three-word production outage alert entry.

Form: exactly three alert words, then a parenthetical reason,
single line, at most 140 characters. Output is deterministic.
"""
import os
from pathlib import Path

# Three alert words: Cache / Poisoned / Itself.
ENTRY = "Cache Poisoned Itself (every user is now Greg, and Greg is sprinting toward the server room)"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
