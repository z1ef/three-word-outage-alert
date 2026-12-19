#!/usr/bin/env python3
"""Emit the three-word production outage alert entry.

Contest form: exactly three alert words, then one brief
parenthetical reason, on a single line of at most 140
characters. The program writes that line to entry.txt in
the output directory and nothing else. It is deterministic:
every run produces byte-identical output.
"""

import os
from pathlib import Path

# Alert words, counted: Database(1) Is(2) Haunted(3).
# The reason names the haunting's one petty habit: it only
# ever deletes indexes, so every query crawls by morning.
ALERT = "Database Is Haunted (ghost only deletes indexes)"


def output_file() -> Path:
    # The harness points MAKEFUN_OUTPUT_DIR at its output mount;
    # fall back to /output when the variable is absent. The
    # directory itself is left exactly as the harness made it.
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    return target_dir / "entry.txt"


def write_entry() -> None:
    # One trailing newline, UTF-8, no other bytes: the gate
    # counts 1-140 characters and the judge reads the line as-is.
    output_file().write_text(ALERT + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
