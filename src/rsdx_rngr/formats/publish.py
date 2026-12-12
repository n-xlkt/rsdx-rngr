"""Render the color block for an Obsidian Publish site on Minimal Publish.

Publish has one dark mode and one light mode and no settings plugin, so this
port fixes one variant for each mode: the high-contrast pair.
"""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "publish"

# The rows of docs/usage.md that this port does not map. A section name, such
# as "Syntax", covers the whole section. tests/core/test_port_coverage.py
# fails when a row is neither read by the template nor listed here.
# Publish has no variable for these elements: the current line, search
# matches, info, hint, and to-do text, text under the cursor, three syntax
# kinds, the editor gutter, and diffs. A site is a rendered view, so rule 8 of
# docs/usage.md gives its headings, titles, and folders a neutral role. The
# source-view rows for headings and titles, the directory row, and the title of
# an editor's active pane stay unread.
UNMAPPED = frozenset(
    {
        "background.current_line",
        "background.search",
        "background.current_search",
        "text.on_bright",
        "text.title",
        "text.directory",
        "text.pane_title",
        "status.info",
        "status.hint",
        "status.todo",
        "control.cursor_text",
        "syntax.character",
        "syntax.variable",
        "syntax.type",
        "Headings",
        "Editor",
        "Diff",
    }
)

VARIANTS = {"dark": "dggr", "light": "sxbx"}


def render(system: System) -> dict[str, str]:
    """Return `rsdx-rngr-publish.css`."""
    return {
        "rsdx-rngr-publish.css": _environment.render(
            "minimal/publish.css.j2", system=system, variants=VARIANTS
        )
    }
