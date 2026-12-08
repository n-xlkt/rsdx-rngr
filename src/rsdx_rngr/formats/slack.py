"""Render each variant as the four colors of a Slack custom theme."""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "slack"


def render(system: System) -> dict[str, str]:
    """Return one Slack file for each variant."""
    return _environment.render_each_variant("slack.txt.j2", ".txt", system)
