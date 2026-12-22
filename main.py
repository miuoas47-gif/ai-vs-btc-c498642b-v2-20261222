#!/usr/bin/env python3
"""One-line call: AI stocks vs Bitcoin over the next 12 months."""
import os
from pathlib import Path

LINE = (
    "AI stocks beat Bitcoin over the next 12 months: they compound earnings "
    "while digesting the capex bill; Bitcoin compounds nothing — a scarce "
    "vault waiting for a bid."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
