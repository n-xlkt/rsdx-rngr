"""Render each variant as a Macchina theme."""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "macchina"

# The rows of docs/usage.md that this port does not map. A section name, such
# as "Syntax", covers the whole section. tests/core/test_port_coverage.py
# fails when a row is neither read by the template nor listed here.
# macchina draws only keys, a separator, and a logo. The palette bar shows the
# terminal palette.
UNMAPPED = frozenset(
    {
        "Backgrounds",
        "Borders",
        "text.pane_title",
        "text.body",
        "text.secondary",
        "text.nav_minor",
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
        "Controls",
        "syntax.keyword",
        "syntax.string",
        "syntax.character",
        "syntax.constant",
        "syntax.special",
        "syntax.comment",
        "syntax.operator",
        "syntax.function",
        "syntax.variable",
        "syntax.type",
        "syntax.tag",
        "Editor",
        "Headings",
        "Markup",
        "Callouts",
        "Diff",
    }
)


def render(system: System) -> dict[str, str]:
    """Return one Macchina theme for each variant."""
    return _environment.render_each_variant("macchina.toml.j2", ".toml", system)
