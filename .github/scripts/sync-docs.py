#!/usr/bin/env python3
"""Copy the generated tables into the documents, between their markers.

Run `uv run rsdx-rngr --format chips` first. CI runs both, and then fails when
a document or dist/ differs from the commit.

Usage:  sync-docs.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# Each document, the name of its markers, and the generated file it holds.
TARGETS = (
    ("README.md", "palette", "dist/chips/palette.md"),
    ("docs/usage.md", "usage", "dist/chips/usage.md"),
)


def sync(document: Path, name: str, source: Path) -> bool:
    """Replace the text between the markers. Return False if one is missing."""
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    section = source.read_text(encoding="utf-8")
    text = document.read_text(encoding="utf-8")
    head, found_start, rest = text.partition(start)
    _, found_end, tail = rest.partition(end)
    if not found_start or not found_end:
        print(f"error: {document.name} needs {start} and {end}", file=sys.stderr)
        return False
    document.write_text(f"{head}{start}\n{section}{end}{tail}", encoding="utf-8")
    return True


def main() -> int:
    """Sync every target."""
    results = [sync(ROOT / doc, name, ROOT / src) for doc, name, src in TARGETS]
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
