"""Render one Obsidian snippet that holds all six variants for Minimal.

Style Settings selects the variant for each mode. The snippet sets the Minimal
scheme variables, so the theme file itself stays as Minimal ships it.
"""

from rsdx_rngr import rules
from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "obsidian"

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
