"""Render a variant palette as the four colors of a Slack custom theme."""

from rsdx_rngr.formats import _environment

NAME = "slack"
EXTENSION = ".txt"


def render(variant_name: str, palette: dict[str, str]) -> str:
    """Return the Slack file content for one variant."""
    return _environment.render("slack.txt.j2", variant_name, palette)
