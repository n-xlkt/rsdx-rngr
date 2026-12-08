"""Command-line driver for the rsdx-rngr generator."""

import argparse
import os
import sys
from pathlib import Path

from rsdx_rngr.core import generation
from rsdx_rngr.formats import (
    alacritty,
    chips,
    ghostty,
    json_export,
    macchina,
    nvim,
    obsidian,
    publish,
    slack,
    zathura,
)
from rsdx_rngr.formats.base import Formatter

FORMATTERS: dict[str, Formatter] = {
    module.NAME: module
    for module in (
        alacritty,
        chips,
        ghostty,
        json_export,
        macchina,
        nvim,
        obsidian,
        publish,
        slack,
        zathura,
    )
}


# Where each tool reads a theme file, under the configuration directory. The
# install copies the files, so a change in dist/ does not reach a live tool
# until the next install.
INSTALL_DIRS = {
    "alacritty": Path("alacritty/themes"),
    "ghostty": Path("ghostty/themes"),
    "macchina": Path("macchina/themes"),
    "zathura": Path("zathura/themes"),
}


def build(format_name: str, output_root: Path) -> list[Path]:
    """Generate one format and return the written paths."""
    files = FORMATTERS[format_name].render(generation.build_system())

    output_dir = output_root / format_name
    output_dir.mkdir(parents=True, exist_ok=True)

    written = []
    for file_name, content in files.items():
        path = output_dir / file_name
        path.write_text(content, encoding="utf-8")
        written.append(path)
    return written


def install(config_home: Path) -> list[Path]:
    """Write each tool's theme files into its theme directory."""
    system = generation.build_system()
    written = []
    for format_name, directory in INSTALL_DIRS.items():
        target = config_home / directory
        target.mkdir(parents=True, exist_ok=True)
        for file_name, content in FORMATTERS[format_name].render(system).items():
            path = target / file_name
            path.write_text(content, encoding="utf-8")
            written.append(path)
    return written


def default_config_home() -> Path:
    """Return $XDG_CONFIG_HOME, or ~/.config when it is not set."""
    return Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config")


def main() -> int:
    """Parse the arguments, run the build, and report the result."""
    parser = argparse.ArgumentParser(description="Generate rsdx-rngr theme files.")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument(
        "-f",
        "--format",
        choices=sorted(FORMATTERS),
        help="The output format to generate.",
    )
    action.add_argument(
        "--install",
        action="store_true",
        help=(
            "Copy the theme files of "
            + ", ".join(sorted(INSTALL_DIRS))
            + " into each tool's theme directory."
        ),
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("dist"),
        help="The directory that receives the generated files.",
    )
    parser.add_argument(
        "--config-home",
        type=Path,
        default=None,
        help="Where --install writes. Default: $XDG_CONFIG_HOME, or ~/.config.",
    )
    args = parser.parse_args()

    try:
        if args.install:
            written = install(args.config_home or default_config_home())
        else:
            written = build(args.format, args.output)
    except OSError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    for path in written:
        print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
