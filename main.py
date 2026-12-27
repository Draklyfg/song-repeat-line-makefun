#!/usr/bin/env python3
"""Write the one-line repeat-song entry to the output folder."""

import os
from pathlib import Path


# Final line: the restart ritual at the tail of the track is the tell.
LOOPED_LINE = (
    "Mr. Brightside by The Killers — 347 headphone plays in one winter; "
    "I restart at 3:36, before the last chorus can end, "
    "so the jealousy never gets to leave."
)


def emit_line() -> None:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LOOPED_LINE, encoding="utf-8")


if __name__ == "__main__":
    emit_line()
