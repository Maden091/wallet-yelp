#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review entry.

Writes the one-liner to $MAKEFUN_OUTPUT_DIR/output.txt and prints it.
Standard library only, deterministic, no network.
"""

import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ Great ambience, terrible management — he panic-sells me at "
    "3 a.m., then buys the same coin back at breakfast."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "output.txt"
    output_file.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(output_file, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
