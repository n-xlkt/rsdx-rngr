"""Render the whole color system as one JSON file.

Every port reads this file instead of a copy of the rules. The module name
avoids a clash with the standard `json` module.
"""

import json

from rsdx_rngr.core.generation import System

NAME = "json"


def render(system: System) -> dict[str, str]:
    """Return the palette, the variants, and their roles as `palette.json`."""
    return {"palette.json": json.dumps(system, indent=2, sort_keys=True) + "\n"}
