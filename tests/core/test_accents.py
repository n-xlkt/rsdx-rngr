"""The accent tiers select one shade per family at a fixed depth.

The Neovim port uses normal, bright, and deep. The Minimal themes also use soft.
"""

import pytest

from rsdx_rngr import rules
from rsdx_rngr.core import generation

MACRO_PALETTE = generation.generate_macro_palette()
CODENAMES = list(rules.VARIANTS_CONFIG)


def _accents(codename: str) -> dict[str, dict[str, str]]:
    return generation.generate_accents(rules.VARIANTS_CONFIG[codename], MACRO_PALETTE)


@pytest.mark.parametrize("codename", CODENAMES)
def test_every_tier_holds_every_family(codename: str) -> None:
    accents = _accents(codename)
    assert list(accents) == ["normal", "bright", "soft", "deep"]
    assert all(list(tier) == rules.COLOR_FAMILIES for tier in accents.values())


@pytest.mark.parametrize("codename", CODENAMES)
def test_normal_and_bright_agree_with_the_terminal_colors(codename: str) -> None:
    config = rules.VARIANTS_CONFIG[codename]
    terminal = generation.generate_variant_palette(config, MACRO_PALETTE)
    accents = _accents(codename)
    for name in generation.ANSI_CHROMATIC_NAMES:
        assert accents["normal"][name] == terminal[f"normal_{name}"]
        assert accents["bright"][name] == terminal[f"bright_{name}"]


@pytest.mark.parametrize("codename", CODENAMES)
def test_deep_sits_at_the_gutter_shade(codename: str) -> None:
    config = rules.VARIANTS_CONFIG[codename]
    gutter = generation.generate_roles(config, MACRO_PALETTE)["gutter"]
    deep = _accents(codename)["deep"]
    index = int(gutter["shade"]) // 100
    for family in rules.COLOR_FAMILIES:
        assert deep[family] == MACRO_PALETTE[family][index]["hex"]


@pytest.mark.parametrize("codename", CODENAMES)
def test_soft_sits_one_step_past_normal_toward_the_background(codename: str) -> None:
    config = rules.VARIANTS_CONFIG[codename]
    step = -1 if config["polarity"] == "dark" else 1
    soft = _accents(codename)["soft"]
    index = config["normal_idx"] - step
    for family in rules.COLOR_FAMILIES:
        assert soft[family] == MACRO_PALETTE[family][index]["hex"]
