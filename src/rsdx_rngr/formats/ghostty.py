"""Render each variant as a Ghostty theme file."""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "ghostty"


def render(system: System) -> dict[str, str]:
    """Return one Ghostty theme file for each variant."""
    return _environment.render_each_variant("ghostty.j2", "", system)
