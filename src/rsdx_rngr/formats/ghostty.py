"""Render each variant as a Ghostty theme file."""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "ghostty"

# The rows of docs/usage.md that this port does not map. A section name, such
# as "Syntax", covers the whole section. tests/core/test_port_coverage.py
# fails when a row is neither read by the template nor listed here.
# Ghostty colors only the terminal: its background, its text, the cursor, and
# the selection. The 16 ANSI colors come from the terminal palette.
UNMAPPED = frozenset(
    {
        "background.secondary",
        "background.raised",
        "background.selected_item",
        "background.current_line",
        "background.search",
        "background.current_search",
        "background.highlight",
        "Borders",
        "text.pane_title",
        "text.secondary",
        "text.nav_minor",
        "text.title",
        "text.subtle",
        "text.faint",
        "text.on_accent",
        "text.on_bright",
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
    """Return one Ghostty theme file for each variant."""
    return _environment.render_each_variant("ghostty.j2", "", system)
