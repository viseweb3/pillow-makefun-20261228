"""Your Pillow's Funniest One-Line Complaint About You — make.fun entry.

Writes one sentence inside the 160-character gate: the pillow files
its grievance about the 3am punching, the drool, and the rent flip.
"""

import os
from pathlib import Path

ENTRY = (
    "You punched me into shape at 3am, drooled on my cold side, "
    "then flipped me like I owed you rent — I'm a pillow, not "
    "your emotional support brick."
)
LIMIT = 160


def render() -> str:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()
    # One sentence, pillow-only grievances, punch word last.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("brick.")
    for beat in ("punched me", "3am", "drooled", "cold side", "flipped me"):
        assert beat in ENTRY, beat
    assert "I'm a pillow" in ENTRY
    return ENTRY


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
