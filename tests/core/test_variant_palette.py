"""The per-variant reduction to 16 ANSI colors and a primary pair.

The black and white tiers invert with the polarity. That branch is the only real
logic in the reduction, so both sides of it are covered here.
"""

import pytest

from rsdx_rngr import rules
from rsdx_rngr.core import generation

MACRO_PALETTE = generation.generate_macro_palette()
CODENAMES = list(rules.VARIANTS_CONFIG)

ANSI_SLOTS = [
    f"{tier}_{name}"
    for tier in ("normal", "bright")
    for name in ("black", "red", "green", "yellow", "blue", "magenta", "cyan", "white")
]


def _palette(codename: str) -> dict[str, str]:
    return generation.generate_variant_palette(
        rules.VARIANTS_CONFIG[codename], MACRO_PALETTE
    )


@pytest.mark.parametrize("codename", CODENAMES)
def test_every_ansi_slot_is_filled(codename: str) -> None:
    palette = _palette(codename)
    assert set(palette) == {*ANSI_SLOTS, "primary_background", "primary_foreground"}


@pytest.mark.parametrize("codename", CODENAMES)
def test_every_value_is_a_hex_color(codename: str) -> None:
    assert all(
        value.startswith("#") and len(value) == 7
        for value in _palette(codename).values()
    )


@pytest.mark.parametrize("codename", CODENAMES)
def test_the_primary_pair_comes_from_the_configured_indices(codename: str) -> None:
    config = rules.VARIANTS_CONFIG[codename]
    palette = _palette(codename)
    background = MACRO_PALETTE[config["bg_family"]][config["bg_idx"]]["hex"]
    foreground = MACRO_PALETTE[config["fg_family"]][config["fg_idx"]]["hex"]
    assert palette["primary_background"] == background
    assert palette["primary_foreground"] == foreground


@pytest.mark.parametrize("codename", CODENAMES)
def test_the_chromatic_accents_come_from_the_accent_indices(codename: str) -> None:
    config = rules.VARIANTS_CONFIG[codename]
    palette = _palette(codename)
    for name in generation.ANSI_CHROMATIC_NAMES:
        family = MACRO_PALETTE[name]
        assert palette[f"normal_{name}"] == family[config["normal_idx"]]["hex"]
        assert palette[f"bright_{name}"] == family[config["bright_idx"]]["hex"]


@pytest.mark.parametrize("codename", CODENAMES)
@pytest.mark.parametrize("slot", ["black", "white", *generation.ANSI_CHROMATIC_NAMES])
def test_bright_holds_more_contrast_than_normal_in_every_slot(
    codename: str, slot: str
) -> None:
    """Bright holds more contrast than normal, in all 8 ANSI slots.

    The mirror must cross the tier that sits away from the foreground. A cross
    on the near tier breaks black and white while the chromatic slots pass.
    """
    config = rules.VARIANTS_CONFIG[codename]
    palette = _palette(codename)
    family = MACRO_PALETTE["gray" if slot in ("black", "white") else slot]
    index = {swatch["hex"]: position for position, swatch in enumerate(family)}

    normal = index[palette[f"normal_{slot}"]]
    bright = index[palette[f"bright_{slot}"]]

    # A lower index is lighter. On a dark background more contrast means
    # lighter, and on a light background it means darker.
    if config["polarity"] == "dark":
        assert bright < normal, (
            f"{codename} {slot}: [{bright}] is not lighter than [{normal}]"
        )
    else:
        assert bright > normal, (
            f"{codename} {slot}: [{bright}] is not darker than [{normal}]"
        )


@pytest.mark.parametrize("codename", CODENAMES)
def test_black_and_white_sit_on_opposite_sides_of_the_ramp(codename: str) -> None:
    """One tier stays near the foreground, and the other mirrors across."""
    palette = _palette(codename)
    gray = {
        swatch["hex"]: position for position, swatch in enumerate(MACRO_PALETTE["gray"])
    }
    black = gray[palette["normal_black"]]
    white = gray[palette["normal_white"]]
    assert black > white, (
        f"{codename}: black [{black}] must be darker than white [{white}]"
    )


@pytest.mark.parametrize("codename", CODENAMES)
def test_the_foreground_differs_from_the_background(codename: str) -> None:
    palette = _palette(codename)
    assert palette["primary_foreground"] != palette["primary_background"]


def test_both_polarities_are_exercised() -> None:
    """The mirror branch has two sides. Neither may go untested."""
    polarities = {rules.VARIANTS_CONFIG[codename]["polarity"] for codename in CODENAMES}
    assert polarities == {"dark", "light"}
