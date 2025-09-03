# src/rsdx_rngr/core/generation.py
# core data generation logic for the color system
# imports rules and uses them to build palette data structures

from coloraide import Color
from rsdx_rngr import rules


def generate_macro_palette():
    """Calculates all 108 colors and returns them in a structured dictionary."""
    palette = {}
    for family in rules.COLOR_FAMILIES:
        palette[family] = []
        for i in range(12):
            l, c, raw_hue = 0, 0, 0
            if family == "gray":
                l, c, raw_hue = rules.LIGHTNESS_RAMP_GRAY[i], 0.012, rules.HUES["green"]
            else:
                l, c, raw_hue = (
                    rules.LIGHTNESS_RAMP_HUES[i],
                    rules.CHROMA_RAMP_HUES[i],
                    rules.HUES[family],
                )

            palette[family].append(
                {
                    "shade": f"{i * 100:04d}",
                    "hex": Color("oklch", [l, c, raw_hue])
                    .convert("srgb")
                    .to_string(hex=True),
                }
            )
    return palette


def generate_variant_palette(config, macro_palette):
    """Generates a 16-color + fg/bg palette for a terminal theme variant."""
    p = {}

    p["primary_background"] = macro_palette[config["bg_family"]][config["bg_idx"]][
        "hex"
    ]
    p["primary_foreground"] = macro_palette[config["fg_family"]][config["fg_idx"]][
        "hex"
    ]

    normal_idx = config["normal_idx"]
    bright_idx = config["bright_idx"]

    p["normal_black"] = macro_palette["gray"][9]["hex"]
    p["normal_white"] = macro_palette["gray"][3]["hex"]
    p["bright_black"] = macro_palette["gray"][5]["hex"]
    p["bright_white"] = macro_palette["gray"][0]["hex"]

    for name in ["red", "green", "yellow", "blue", "magenta", "cyan"]:
        p[f"normal_{name}"] = macro_palette[name][normal_idx]["hex"]
        p[f"bright_{name}"] = macro_palette[name][bright_idx]["hex"]

    return p
