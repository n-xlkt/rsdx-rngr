"""The 10 structural roles step away from the variant background.

The Neovim port uses the same roles. A role that moves here moves there too.
"""

import pytest

from rsdx_rngr import rules
from rsdx_rngr.core import generation

MACRO_PALETTE = generation.generate_macro_palette()
CODENAMES = list(rules.VARIANTS_CONFIG)
ROLE_NAMES = [
    "bg",
    "deeper_bg",
    "subtle_bg",
    "gutter",
    "conceal",
    "comment",
    "muted_fg",
    "dim_fg",
    "fg",
    "bright_fg",
]
TIER_PAIRS = [("dggr", "sxbx"), ("rpls", "zrdn"), ("crsl", "kxxn")]


def _roles(codename: str) -> dict[str, generation.RoleSwatch]:
    return generation.generate_roles(rules.VARIANTS_CONFIG[codename], MACRO_PALETTE)


def _index(role: generation.RoleSwatch) -> int:
    return int(role["shade"]) // 100


@pytest.mark.parametrize("codename", CODENAMES)
def test_every_role_is_present(codename: str) -> None:
    assert list(_roles(codename)) == ROLE_NAMES


@pytest.mark.parametrize("codename", CODENAMES)
def test_every_role_names_a_real_swatch(codename: str) -> None:
    for role in _roles(codename).values():
        swatch = MACRO_PALETTE[role["family"]][_index(role)]
        assert (role["hex"], role["name"]) == (swatch["hex"], swatch["name"])


@pytest.mark.parametrize("codename", CODENAMES)
def test_bg_and_fg_are_the_primary_pair(codename: str) -> None:
    config = rules.VARIANTS_CONFIG[codename]
    terminal = generation.generate_variant_palette(config, MACRO_PALETTE)
    roles = _roles(codename)
    assert roles["bg"]["hex"] == terminal["primary_background"]
    assert roles["fg"]["hex"] == terminal["primary_foreground"]


@pytest.mark.parametrize("codename", CODENAMES)
def test_comment_is_gray_at_the_normal_accent(codename: str) -> None:
    config = rules.VARIANTS_CONFIG[codename]
    comment = _roles(codename)["comment"]
    assert comment["family"] == "gray"
    assert _index(comment) == config["normal_idx"]


@pytest.mark.parametrize("codename", CODENAMES)
def test_the_background_roles_step_toward_the_foreground(codename: str) -> None:
    """Each background role sits at least as far from bg as the one before."""
    config = rules.VARIANTS_CONFIG[codename]
    step = -1 if config["polarity"] == "dark" else 1
    roles = _roles(codename)
    distances = [
        (_index(roles[name]) - config["bg_idx"]) * step
        for name in ("deeper_bg", "bg", "subtle_bg", "gutter", "conceal")
    ]
    assert distances == sorted(distances)


@pytest.mark.parametrize(("dark", "light"), TIER_PAIRS)
def test_a_light_variant_mirrors_the_roles_of_its_dark_partner(
    dark: str, light: str
) -> None:
    dark_roles, light_roles = _roles(dark), _roles(light)
    for name in ROLE_NAMES:
        assert light_roles[name]["family"] == dark_roles[name]["family"]
        assert _index(light_roles[name]) == rules.LAST_SHADE - _index(dark_roles[name])
