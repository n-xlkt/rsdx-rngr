"""Every swatch carries one name, and each name names one swatch.

The golden file in test_palette.py holds the names themselves, so a rename
fails there.
"""

import re

from rsdx_rngr import rules
from rsdx_rngr.names import SWATCH_NAMES

ALL_NAMES = [name for family in rules.COLOR_FAMILIES for name in SWATCH_NAMES[family]]


def test_every_family_names_each_of_its_shades() -> None:
    assert list(SWATCH_NAMES) == rules.COLOR_FAMILIES
    assert all(len(names) == rules.SHADES_PER_FAMILY for names in SWATCH_NAMES.values())


def test_every_name_is_unique() -> None:
    assert len(set(ALL_NAMES)) == len(ALL_NAMES) == 108


def test_every_name_is_lower_case_words() -> None:
    bad = [name for name in ALL_NAMES if not re.fullmatch(r"[a-z]+( [a-z]+)*", name)]
    assert not bad, f"not lower-case words: {bad}"
