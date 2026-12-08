"""Render each variant as a Macchina theme."""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "macchina"


def render(system: System) -> dict[str, str]:
    """Return one Macchina theme for each variant."""
    return _environment.render_each_variant("macchina.toml.j2", ".toml", system)
