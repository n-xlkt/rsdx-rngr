"""Render one Obsidian snippet that holds all six variants for Minimal.

Style Settings selects the variant for each mode. The snippet sets the Minimal
scheme variables, so the theme file itself stays as Minimal ships it.
"""

from rsdx_rngr import rules
from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "obsidian"

# The rows of docs/usage.md that this port does not map. A section name, such
# as "Syntax", covers the whole section. tests/core/test_port_coverage.py
# fails when a row is neither read by the template nor listed here.
# Obsidian has no variable for these elements: the current line, the title
# of a pane, the outline on the pane background, info, hint, and to-do text,
# text under the cursor, three syntax kinds, the editor gutter, and diffs.
UNMAPPED = frozenset(
    {
        "background.current_line",
        "text.pane_title",
        "text.nav_minor",
        "status.info",
        "status.hint",
        "status.todo",
        "control.cursor_text",
        "syntax.character",
        "syntax.variable",
        "syntax.type",
        "Editor",
        "Diff",
    }
)

# Minimal adds these classes for its background-contrast setting. The mapping
# block covers them, so that setting cannot override the variant colors.
_MODIFIERS = {
    "dark": ("tonal", "contrast", "black"),
    "light": ("tonal", "contrast", "white"),
}
_DEFAULTS = {
    "dark": rules.DEFAULT_VARIANT,
    "light": rules.VARIANT_ALIASES["rsdx-rngr-light"],
}


def render(system: System) -> dict[str, str]:
    """Return `rsdx-rngr.css`."""
    return {
        "rsdx-rngr.css": _environment.render(
            "minimal/obsidian.css.j2",
            system=system,
            modifiers=_MODIFIERS,
            defaults=_DEFAULTS,
        )
    }
