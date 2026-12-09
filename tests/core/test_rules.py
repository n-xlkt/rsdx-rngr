"""The ramps decrease at every step, and each variant pair stays inverted."""

from itertools import pairwise

import pytest

from rsdx_rngr import rules

TIER_PAIRS = [
    ("high", "dggr", "sxbx"),
    ("mid", "rpls", "zrdn"),
    ("low", "crsl", "kxxn"),
]
CODENAMES = list(rules.VARIANTS_CONFIG)


def _offsets(codename: str) -> tuple[int, int, int]:
    """Return the normal, bright, and foreground offsets from the background."""
    config = rules.VARIANTS_CONFIG[codename]
    step = -1 if config["polarity"] == "dark" else 1
    background = config["bg_idx"]
    return (
        (config["normal_idx"] - background) * step,
        (config["bright_idx"] - background) * step,
        (config["fg_idx"] - background) * step,
    )


def test_lightness_ramp_decreases_monotonically() -> None:
    assert all(a > b for a, b in pairwise(rules.LIGHTNESS_RAMP_HUES))


def test_gray_ramp_decreases_monotonically() -> None:
    assert all(a > b for a, b in pairwise(rules.LIGHTNESS_RAMP_GRAY))


def test_gray_ramp_spans_wider_than_the_hue_ramp() -> None:
    hues = rules.LIGHTNESS_RAMP_HUES
    gray = rules.LIGHTNESS_RAMP_GRAY
    assert gray[0] > hues[0]
    assert gray[-1] < hues[-1]


def test_chroma_ramp_is_a_palindrome() -> None:
    ramp = rules.CHROMA_RAMP_HUES
    assert ramp == ramp[::-1]


def test_hue_wheel_mirrors_about_one_axis() -> None:
    chain = list(rules.HUES)
    steps = [
        (rules.HUES[a] - rules.HUES[b]) % 360 for a, b in pairwise([*chain, chain[0]])
    ]
    assert sum(steps) == 360
    assert any(
        all(
            steps[(axis + k) % len(steps)] == steps[(axis - k) % len(steps)]
            for k in range(1, len(steps) // 2)
        )
        for axis in range(len(steps))
    )


def test_every_ramp_covers_one_shade_per_family() -> None:
    for ramp in (
        rules.LIGHTNESS_RAMP_HUES,
        rules.LIGHTNESS_RAMP_GRAY,
        rules.CHROMA_RAMP_HUES,
    ):
        assert len(ramp) == rules.SHADES_PER_FAMILY


@pytest.mark.parametrize(("tier", "dark", "light"), TIER_PAIRS)
def test_paired_variants_invert_their_primary_indices(
    tier: str, dark: str, light: str
) -> None:
    assert tier  # the tier names the pair under test
    a, b = rules.VARIANTS_CONFIG[dark], rules.VARIANTS_CONFIG[light]
    assert b["bg_idx"] == rules.LAST_SHADE - a["bg_idx"]
    assert b["fg_idx"] == rules.LAST_SHADE - a["fg_idx"]


@pytest.mark.parametrize(("tier", "dark", "light"), TIER_PAIRS)
def test_paired_variants_share_their_accent_offsets(
    tier: str, dark: str, light: str
) -> None:
    assert tier
    assert _offsets(dark)[:2] == _offsets(light)[:2]


@pytest.mark.parametrize("codename", CODENAMES)
def test_bright_holds_more_contrast_than_normal(codename: str) -> None:
    normal, bright, _ = _offsets(codename)
    assert bright > normal


@pytest.mark.parametrize("codename", CODENAMES)
def test_accent_gap_is_uniform(codename: str) -> None:
    normal, bright, _ = _offsets(codename)
    assert bright - normal == rules.ACCENT_GAP


@pytest.mark.parametrize("codename", CODENAMES)
def test_accents_lie_between_background_and_foreground(codename: str) -> None:
    normal, bright, foreground = _offsets(codename)
    assert 0 < normal < foreground
    assert 0 < bright < foreground


@pytest.mark.parametrize("codename", CODENAMES)
def test_every_index_addresses_a_real_shade(codename: str) -> None:
    config = rules.VARIANTS_CONFIG[codename]
    for key in ("bg_idx", "fg_idx", "normal_idx", "bright_idx"):
        assert 0 <= config[key] <= rules.LAST_SHADE


@pytest.mark.parametrize("codename", CODENAMES)
def test_polarity_agrees_with_the_background(codename: str) -> None:
    config = rules.VARIANTS_CONFIG[codename]
    is_dark = config["bg_idx"] > rules.LAST_SHADE / 2
    assert is_dark == (config["polarity"] == "dark")


def test_the_six_codenames_cover_every_tier_and_polarity() -> None:
    expected = {
        (tier, polarity) for tier in rules.TIER_INSET for polarity in ("dark", "light")
    }
    assert set(rules.VARIANT_CODENAMES) == expected
    assert len(rules.VARIANTS_CONFIG) == len(expected)
