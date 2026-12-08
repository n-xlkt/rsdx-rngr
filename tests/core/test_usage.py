"""The usage guide names real roles and accents, and each variant resolves it.

A row that names an unknown role or tier fails here, before a port reads it.
"""

import pytest

from rsdx_rngr.core import generation
from rsdx_rngr.usage import Use, rows

SYSTEM = generation.build_system()
ROWS = rows()
SWATCH_HEXES = {
    swatch["hex"] for shades in SYSTEM["palette"].values() for swatch in shades
}
DEFAULT = SYSTEM["variants"][SYSTEM["default"]]


def test_each_slot_appears_once() -> None:
    assert len({use.slot for use in ROWS}) == len(ROWS)


@pytest.mark.parametrize("use", ROWS, ids=lambda use: use.slot)
def test_each_row_names_a_role_or_a_tier_and_a_family(use: Use) -> None:
    words = use.color.split(" ")
    if len(words) == 1:
        assert words[0] in DEFAULT["roles"]
    else:
        tier, family = words
        assert tier in DEFAULT["accents"]
        assert family in SYSTEM["families"]


@pytest.mark.parametrize("codename", sorted(SYSTEM["variants"]))
def test_each_variant_resolves_every_row_to_a_swatch(codename: str) -> None:
    resolved = SYSTEM["variants"][codename]["usage"]
    assert list(resolved) == [use.slot for use in ROWS]
    assert {entry["hex"] for entry in resolved.values()} <= SWATCH_HEXES


def test_an_unknown_color_name_raises() -> None:
    with pytest.raises(KeyError):
        generation.generate_usage(DEFAULT["roles"], {"normal": {}})


# Rule 9: render-markdown.nvim sorts each callout type, and each sort takes the
# row of the same meaning.
CALLOUT_SORTS = {
    "callout.info": "status.info",
    "callout.success": "status.success",
    "callout.hint": "status.hint",
    "callout.warning": "status.warning",
    "callout.error": "status.error",
    "callout.quote": "markup.quote",
}


def test_each_callout_sort_takes_the_row_of_the_same_meaning() -> None:
    color = {use.slot: use.color for use in rows()}
    assert {slot for slot in color if slot.startswith("callout.")} == set(CALLOUT_SORTS)
    for callout, meaning in CALLOUT_SORTS.items():
        assert color[callout] == color[meaning]
