#!/usr/bin/env python3
"""Copy the generated palette tables into README.md, between the markers.

Run `uv run rsdx-rngr --format chips` first. CI runs both, and then fails when
README.md or dist/ differs from the commit.

Usage:  sync-readme.py
"""

import sys
from pathlib import Path

START = "<!-- palette:start -->"
END = "<!-- palette:end -->"
ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    """Replace the text between the markers with dist/chips/palette.md."""
    readme = ROOT / "README.md"
    section = (ROOT / "dist" / "chips" / "palette.md").read_text(encoding="utf-8")
    text = readme.read_text(encoding="utf-8")
    head, start, rest = text.partition(START)
    _, end, tail = rest.partition(END)
    if not start or not end:
        print(f"error: README.md needs {START} and {END}", file=sys.stderr)
        return 1
    readme.write_text(f"{head}{START}\n{section}{END}{tail}", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
