"""Render each variant as a zathurarc color block."""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "zathura"

# The rows of docs/usage.md that this port does not map. A section name, such
# as "Syntax", covers the whole section. tests/core/test_port_coverage.py
# fails when a row is neither read by the template nor listed here.
# Zathura has no syntax, links, headings, borders, or controls to color.
UNMAPPED = frozenset(
    {
        "background.current_line",
        "background.selection",
        "background.highlight",
        "Borders",
        "text.pane_title",
        "text.nav_minor",
        "text.title",
        "text.faint",
        "text.on_bright",
        "text.link",
        "text.link_visited",
        "text.link_hover",
        "text.url",
        "text.tag",
        "text.directory",
        "status.info",
        "status.hint",
        "status.todo",
        "Controls",
        "Syntax",
        "Editor",
        "Headings",
        "Markup",
        "Callouts",
        "Diff",
    }
)


def render(system: System) -> dict[str, str]:
    """Return one zathurarc color block for each variant."""
    return _environment.render_each_variant("zathura.j2", "", system)
