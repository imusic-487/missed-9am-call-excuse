"""Entry for the make.fun bounty "Missed the 9 AM Call? Best One-Line Excuse Wins".

Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt
when the variable is unset), creating the directory if needed. Only if that
write fails with an OSError does it fall back to a repo-relative
output/entry.txt next to this file.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I was on time for the 9 AM call — just in yesterday's link, "
    "giving my best update ever to an empty room."
)


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(EXCUSE, encoding="utf-8")
        return target
    except OSError:
        fallback_dir = Path(__file__).resolve().parent / "output"
        fallback_dir.mkdir(parents=True, exist_ok=True)
        target = fallback_dir / "entry.txt"
        target.write_text(EXCUSE, encoding="utf-8")
        return target


if __name__ == "__main__":
    write_entry()
