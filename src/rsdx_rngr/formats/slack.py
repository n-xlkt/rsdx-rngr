"""Render each variant as the four colors of a Slack custom theme."""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "slack"

# The rows of docs/usage.md that this port does not map. A section name, such
# as "Syntax", covers the whole section. tests/core/test_port_coverage.py
# fails when a row is neither read by the template nor listed here.
# A Slack theme holds four colors only.
UNMAPPED = frozenset(
    {
        "background.pane",
        "background.raised",
        "background.selected_item",
        "background.current_line",
        "background.selection",
        "background.search",
        "background.current_search",
        "background.highlight",
        "Borders",
        "text.pane_title",
        "text.body",
        "text.secondary",
        "text.nav_minor",
        "text.title",
        "text.subtle",
        "text.faint",
        "text.on_accent",
        "text.on_bright",
        "text.link",
        "text.link_hover",
        "text.url",
        "text.tag",
        "text.directory",
        "status.warning",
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
    """Return one Slack file for each variant."""
    return _environment.render_each_variant("slack.txt.j2", ".txt", system)
