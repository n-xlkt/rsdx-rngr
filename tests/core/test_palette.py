"""The palette must stay inside the sRGB gamut, and its values must not drift.

One golden file holds all 108 values and names. A per-value assertion would
repeat the same check 108 times and prove nothing more.
"""

from pathlib import Path

from rsdx_rngr import rules
from rsdx_rngr.core import generation

GOLDEN = Path(__file__).parent / "golden_macro_palette.txt"

MACRO_PALETTE = generation.generate_macro_palette()
SWATCHES = [
    (family, index)
    for family in rules.COLOR_FAMILIES
    for index in range(rules.SHADES_PER_FAMILY)
]


def _render() -> str:
    lines = [
        f"{family}{index * 100:04d} {swatch['hex']} {swatch['name']}"
        for family, shades in MACRO_PALETTE.items()
        for index, swatch in enumerate(shades)
    ]
    return "\n".join(lines) + "\n"


def test_the_palette_holds_nine_families_of_twelve() -> None:
    assert set(MACRO_PALETTE) == set(rules.COLOR_FAMILIES)
    assert all(
        len(shades) == rules.SHADES_PER_FAMILY for shades in MACRO_PALETTE.values()
    )
    assert sum(len(shades) for shades in MACRO_PALETTE.values()) == 108


def test_every_swatch_is_inside_the_srgb_gamut() -> None:
    """Guard the silent clip in to_string(hex=True).

    Nothing else stops a larger chroma ramp from distorting hue and chroma with
    no error, which would break the round trip from the recorded coordinates.
    """
    outside = [
        f"{family}{index * 100:04d}"
        for family, index in SWATCHES
        if not generation.swatch_color(family, index).in_gamut("srgb")
    ]
    assert not outside, f"outside the sRGB gamut: {', '.join(outside)}"


def test_the_palette_matches_the_golden_file() -> None:
    assert _render() == GOLDEN.read_text(encoding="utf-8")
