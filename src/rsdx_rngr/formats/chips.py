"""Render a color chip for each swatch, and the tables that show them.

GitHub does not draw a swatch next to a hex value in a repository file, and it
removes inline SVG. A small SVG file for each swatch shows in every Markdown
viewer, and the factory writes it as text.
"""

from rsdx_rngr.core.generation import Swatch, System
from rsdx_rngr.formats import _environment
from rsdx_rngr.usage import USAGE

NAME = "chips"

# The README links each chip from the repository root.
CHIP_DIR = "dist/chips"


def render(system: System) -> dict[str, str]:
    """Return one SVG file for each swatch, `palette.md`, and `usage.md`."""
    edge = system["palette"]["gray"][5]["hex"]
    chips: dict[str, tuple[str, Swatch]] = {
        swatch["hex"]: (f"{family}-{swatch['shade']}.svg", swatch)
        for family, swatches in system["palette"].items()
        for swatch in swatches
    }
    files = {
        file_name: _environment.render("chips/chip.svg.j2", swatch=swatch, edge=edge)
        for file_name, swatch in chips.values()
    }
    files["palette.md"] = _environment.render(
        "chips/palette.md.j2", system=system, chips=chips, chip_dir=CHIP_DIR
    )
    files["usage.md"] = _environment.render(
        "chips/usage.md.j2", system=system, chips=chips, chip_dir=CHIP_DIR, usage=USAGE
    )
    return files
