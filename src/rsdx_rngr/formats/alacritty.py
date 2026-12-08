"""Render a variant palette as an Alacritty TOML color block."""

from rsdx_rngr.formats import _environment

NAME = "alacritty"
EXTENSION = ".toml"


def render(variant_name: str, palette: dict[str, str]) -> str:
    """Return the Alacritty file content for one variant."""
    return _environment.render("alacritty.toml.j2", variant_name, palette)
