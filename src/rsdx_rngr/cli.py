"""Command-line driver for the rsdx-rngr generator."""

import argparse
import sys
from pathlib import Path

from rsdx_rngr import rules
from rsdx_rngr.core import generation
from rsdx_rngr.formats import alacritty, slack
from rsdx_rngr.formats.base import Formatter

FORMATTERS: dict[str, Formatter] = {
    alacritty.NAME: alacritty,
    slack.NAME: slack,
}


def build(format_name: str, output_root: Path) -> list[Path]:
    """Generate every variant for one format and return the written paths."""
    formatter = FORMATTERS[format_name]
    macro_palette = generation.generate_macro_palette()

    output_dir = output_root / format_name
    output_dir.mkdir(parents=True, exist_ok=True)

    written = []
    for name, config in rules.VARIANTS_CONFIG.items():
        variant_palette = generation.generate_variant_palette(config, macro_palette)
        content = formatter.render(name, variant_palette)
        path = output_dir / f"rsdx-rngr-{name}{formatter.EXTENSION}"
        path.write_text(content, encoding="utf-8")
        written.append(path)
    return written


def main() -> int:
    """Parse the arguments, run the build, and report the result."""
    parser = argparse.ArgumentParser(description="Generate rsdx-rngr theme files.")
    parser.add_argument(
        "-f",
        "--format",
        choices=sorted(FORMATTERS),
        required=True,
        help="The output format to generate.",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("dist"),
        help="The directory that receives the generated files.",
    )
    args = parser.parse_args()

    try:
        written = build(args.format, args.output)
    except OSError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    for path in written:
        print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
