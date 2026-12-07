#!/usr/bin/env python3
"""Entry for make.fun competition u-crisp-walrus-32: The GPS Has No Idea
Where You Are.

Writes one line of dialogue, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "In 400 metres, turn left at the junction we just passed. "
    "Stay calm \u2014 I have already planned a new route, and it is also wrong."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
