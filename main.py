"""The Funniest One-Line Late Excuse.

Writes one single-sentence excuse to entry.txt (UTF-8, 1-160 chars).
Draft angle: a toddler, a freezer, and a shoe that turned up somewhere
no shoe should be. Standard library only.
"""

import os
from pathlib import Path

# Revised: "one shoe" + "her freezer" + "frozen peas" makes the image
# land in one clause — the peas wearing the shoe is the single beat.
LINE = (
    "Sorry I'm late — my neighbour's toddler hid one shoe in her freezer, "
    "and I only found it because the frozen peas were wearing it."
)

assert 1 <= len(LINE) <= 160 and LINE.strip(), "line outside 1-160 gate"


def main() -> None:
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
