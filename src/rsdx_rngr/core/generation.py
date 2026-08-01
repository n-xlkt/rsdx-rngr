"""Derivation of the macro palette and the per-variant reductions."""

from coloraide import Color

from rsdx_rngr import rules

type Swatch = dict[str, str]
type MacroPalette = dict[str, list[Swatch]]
type VariantPalette = dict[str, str]

GRAY_CHROMA = 0.012
ANSI_CHROMATIC_NAMES = ("red", "green", "yellow", "blue", "magenta", "cyan")


def swatch_color(family: str, index: int) -> Color:
    """Return the OKLCH color the rules specify for one swatch."""
    if family == "gray":
        lightness = rules.LIGHTNESS_RAMP_GRAY[index]
        chroma, hue = GRAY_CHROMA, rules.HUES["green"]
    else:
        lightness = rules.LIGHTNESS_RAMP_HUES[index]
        chroma, hue = rules.CHROMA_RAMP_HUES[index], rules.HUES[family]
    return Color("oklch", [lightness, chroma, hue])


def generate_macro_palette() -> MacroPalette:
    """Return all 108 colors, keyed by family."""
    return {
        family: [
            {
                "shade": f"{index * 100:04d}",
                "hex": swatch_color(family, index).convert("srgb").to_string(hex=True),
            }
            for index in range(rules.SHADES_PER_FAMILY)
        ]
        for family in rules.COLOR_FAMILIES
    }


def generate_variant_palette(
    config: rules.VariantConfig, macro_palette: MacroPalette
) -> VariantPalette:
    """Return the 16 ANSI colors and the primary pair for one variant."""
    gray = macro_palette["gray"]
    normal_idx = config["normal_idx"]
    bright_idx = config["bright_idx"]
    mirror = rules.LAST_SHADE

    palette: VariantPalette = {
        "primary_background": macro_palette[config["bg_family"]][config["bg_idx"]][
            "hex"
        ],
        "primary_foreground": macro_palette[config["fg_family"]][config["fg_idx"]][
            "hex"
        ],
    }

    # Black and white invert between the polarities. The tier nearer the
    # foreground keeps the accent indices. The opposite tier mirrors them across
    # the ramp, and swaps normal for bright as it does, so that bright still
    # holds more contrast than normal. Without the mirror, one of the two ends
    # collapses into the background.
    near, far = (
        ("white", "black") if config["polarity"] == "dark" else ("black", "white")
    )

    palette[f"normal_{near}"] = gray[normal_idx]["hex"]
    palette[f"bright_{near}"] = gray[bright_idx]["hex"]
    palette[f"normal_{far}"] = gray[mirror - bright_idx]["hex"]
    palette[f"bright_{far}"] = gray[mirror - normal_idx]["hex"]

    for name in ANSI_CHROMATIC_NAMES:
        palette[f"normal_{name}"] = macro_palette[name][normal_idx]["hex"]
        palette[f"bright_{name}"] = macro_palette[name][bright_idx]["hex"]

    return palette
