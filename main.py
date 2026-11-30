#!/usr/bin/env python3
"""Write the deadline excuse entry to entry.txt."""

import os
from pathlib import Path

ENTRY_LINE = "I'm locked in the office toilet. The cleaner is outside singing. She knows. She's on the second verse now."


def main() -> None:
    if not 1 <= len(ENTRY_LINE) <= 120:
        raise ValueError("Entry line must be between 1 and 120 characters.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_LINE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
