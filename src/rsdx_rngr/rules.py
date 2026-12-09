"""Calculated rules for the rsdx-rngr color system.

Every value here is a design decision. The ramps and the hue chain are computed
rather than tabulated, so a change to one constant propagates by construction.
"""

from itertools import accumulate
from typing import Literal, TypedDict

Polarity = Literal["dark", "light"]
Contrast = Literal["high", "mid", "low"]


class VariantConfig(TypedDict):
    """The resolved indices for one variant."""

    contrast: Contrast
    polarity: Polarity
    bg_family: str
    bg_idx: int
    fg_family: str
    fg_idx: int
    normal_idx: int
    bright_idx: int


# The chain is sequential: each hue is an interval below the previous one.
# Around the wheel, the intervals mirror about the step from magenta to blue,
# the one wide step. tests/core/test_rules.py holds that symmetry.
HUES = {}
HUES["green"] = 140
HUES["yellow"] = HUES["green"] - 44
HUES["orange"] = HUES["yellow"] - 44
HUES["red"] = HUES["orange"] - 44
HUES["pink"] = HUES["red"] - 44
HUES["magenta"] = HUES["pink"] - 44
HUES["blue"] = HUES["magenta"] - 52
HUES["cyan"] = HUES["blue"] - 44

_LIGHTNESS_DELTAS = [-4, -4, -4, -8, -12, -12, -12, -8, -4, -4, -4]
LIGHTNESS_RAMP_HUES = [
    value / 100.0 for value in accumulate(_LIGHTNESS_DELTAS, initial=96)
]

# The chroma ramp is a palindrome: it rises to the mid tones and falls back.
_CHROMA_HALF_RAMP = [16, 32, 40, 48, 56, 60]
CHROMA_RAMP_HUES = [
    value / 1000.0 for value in _CHROMA_HALF_RAMP + _CHROMA_HALF_RAMP[::-1]
]

# Gray needs a wider span than the hues, because it carries the primary pair.
LIGHTNESS_RAMP_GRAY = list(LIGHTNESS_RAMP_HUES)
LIGHTNESS_RAMP_GRAY[0] = 0.9856
LIGHTNESS_RAMP_GRAY[11] = 0.160

SHADES_PER_FAMILY = 12
LAST_SHADE = SHADES_PER_FAMILY - 1

# Each tier is an inset from both ends of the ramp. The dark member takes its
# background from the far end, and the light member mirrors it. Inversion is
# therefore structural: a light variant cannot disagree with its dark partner.
TIER_INSET = {"high": 0, "mid": 2, "low": 3}

# How far the normal accent sits from the background, measured toward the
# foreground. With these depths, every tier puts the normal accent on the
# middle pair of the ramp.
#
# The low tier must not use 2. The mirrored ANSI tier lands on LAST - bright,
# so a depth that makes normal + bright equal LAST collapses black onto white.
# tests/core/test_variant_palette.py holds that check.
TIER_NORMAL_DEPTH = {"high": 6, "mid": 4, "low": 3}

# The bright accent always sits one step beyond the normal accent, away from the
# background. The sign of the step comes from the polarity, so bright always
# holds more contrast than normal. A transposition cannot be expressed.
ACCENT_GAP = 1

TIER_FAMILY = {"high": "gray", "mid": "gray", "low": "green"}

VARIANT_CODENAMES: dict[tuple[Contrast, Polarity], str] = {
    ("high", "dark"): "dggr",
    ("high", "light"): "sxbx",
    ("mid", "dark"): "rpls",
    ("mid", "light"): "zrdn",
    ("low", "dark"): "crsl",
    ("low", "light"): "kxxn",
}


def _derive_variant(contrast: Contrast, polarity: Polarity) -> VariantConfig:
    """Return one variant configuration from its contrast tier and polarity."""
    inset = TIER_INSET[contrast]
    family = TIER_FAMILY[contrast]
    is_dark = polarity == "dark"

    # Toward the foreground is toward the opposite end of the ramp.
    step = -1 if is_dark else 1
    bg_idx = LAST_SHADE - inset if is_dark else inset
    normal_depth = TIER_NORMAL_DEPTH[contrast]

    return {
        "contrast": contrast,
        "polarity": polarity,
        "bg_family": family,
        "bg_idx": bg_idx,
        "fg_family": family,
        "fg_idx": LAST_SHADE - bg_idx,
        "normal_idx": bg_idx + normal_depth * step,
        "bright_idx": bg_idx + (normal_depth + ACCENT_GAP) * step,
    }


DEFAULT_VARIANT = "rpls"

# An alias helps discovery. It resolves to a codename and never replaces it.
VARIANT_ALIASES = {"rsdx-rngr-dark": "rpls", "rsdx-rngr-light": "zrdn"}

VARIANTS_CONFIG = {
    codename: _derive_variant(contrast, polarity)
    for (contrast, polarity), codename in VARIANT_CODENAMES.items()
}

COLOR_FAMILIES = [
    "gray",
    "red",
    "orange",
    "yellow",
    "green",
    "cyan",
    "blue",
    "magenta",
    "pink",
]
