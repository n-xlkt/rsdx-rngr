"""Render each variant as an Alacritty TOML color block."""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "alacritty"


def render(system: System) -> dict[str, str]:
    """Return one Alacritty file for each variant."""
    return _environment.render_each_variant("alacritty.toml.j2", ".toml", system)
