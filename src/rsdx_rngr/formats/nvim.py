"""Render the two data files that the Neovim port vendors.

`rsdx-rngr.nvim` copies `palette.lua`, `variants.lua`, and `usage.lua` from
here. Its highlight groups stay hand-written in that repository, and its tests
check them against `usage.lua`.
"""

from rsdx_rngr.core.generation import System
from rsdx_rngr.formats import _environment

NAME = "nvim"


def render(system: System) -> dict[str, str]:
    """Return `palette.lua`, `variants.lua`, and `usage.lua`."""
    return {
        file_name: _environment.render(f"nvim/{file_name}.j2", system=system)
        for file_name in ("palette.lua", "variants.lua", "usage.lua")
    }
