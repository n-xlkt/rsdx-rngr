"""Render each variant as an Alacritty TOML color block."""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "alacritty"

# The rows of docs/usage.md that this port does not map. A section name, such
# as "Syntax", covers the whole section. tests/core/test_port_coverage.py
# fails when a row is neither read by the template nor listed here.
# Alacritty colors only the terminal: its background, its text, the cursor, the
# selection, and search matches. The 16 ANSI colors come from the terminal palette.
UNMAPPED = frozenset(
    {
        "background.secondary",
        "background.raised",
        "background.selected_item",
        "background.current_line",
        "background.highlight",
        "Borders",
        "text.pane_title",
        "text.secondary",
        "text.nav_minor",
        "text.title",
        "text.subtle",
        "text.faint",
        "text.on_accent",
        "text.link",
        "text.link_visited",
        "text.link_hover",
        "text.url",
        "text.tag",
        "text.directory",
        "Status",
        "control.accent",
        "control.accent_hover",
        "Syntax",
        "Editor",
        "Headings",
        "Markup",
        "Callouts",
        "Diff",
    }
)


def render(system: System) -> dict[str, str]:
    """Return one Alacritty file for each variant."""
    return _environment.render_each_variant("alacritty.toml.j2", ".toml", system)
