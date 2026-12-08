"""Render the color block for an Obsidian Publish site on Minimal Publish.

Publish has one dark mode and one light mode and no settings plugin, so this
port fixes one variant for each mode: the high-contrast pair.
"""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "publish"

VARIANTS = {"dark": "sknt", "light": "sxbx"}


def render(system: System) -> dict[str, str]:
    """Return `rsdx-rngr-publish.css`."""
    return {
        "rsdx-rngr-publish.css": _environment.render(
            "minimal/publish.css.j2", system=system, variants=VARIANTS
        )
    }
