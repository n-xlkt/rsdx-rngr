"""Render each variant as a zathurarc color block."""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "zathura"


def render(system: System) -> dict[str, str]:
    """Return one zathurarc color block for each variant."""
    return _environment.render_each_variant("zathura.j2", "", system)
