# prog_swatch.py
# A script to generate the rsdx-rngr 108-color swatch text file
# or the 6 Alacritty theme files based on the final approved proposal.

import os
import argparse
from coloraide import Color

# =============================================================================
# PROGRAMMATIC CALCULATION OF THE DESIGN SYSTEM RULES
# =============================================================================

# --- 1. Calculate Hues (Sequential Chaining) ---
HUES = {}
HUES["green"] = 140
HUES["yellow"] = HUES["green"] - 48
HUES["orange"] = HUES["yellow"] - 48
HUES["red"] = HUES["orange"] - 48
HUES["pink"] = HUES["red"] - 24
HUES["magenta"] = HUES["pink"] - 48
HUES["blue"] = HUES["magenta"] - 48
HUES["cyan"] = HUES["blue"] - 48

# --- 2. Calculate Hued Lightness Ramp ---
LIGHTNESS_RAMP_HUES = []
lightness_deltas = [-4, -4, -4, -8, -12, -12, -12, -8, -4, -4, -4]
current_lightness = 96
LIGHTNESS_RAMP_HUES.append(current_lightness / 100.0)
for delta in lightness_deltas:
    current_lightness += delta
    LIGHTNESS_RAMP_HUES.append(current_lightness / 100.0)

# --- 3. Calculate Hued Chroma Ramp ---
CHROMA_RAMP_HUES = []
chroma_half_ramp_integers = [12, 36, 40, 44, 48, 60]
full_ramp_integers = chroma_half_ramp_integers + list(
    reversed(chroma_half_ramp_integers)
)
for value in full_ramp_integers:
    CHROMA_RAMP_HUES.append(value / 1000.0)

# --- 4. Calculate Gray Lightness Ramp ---
LIGHTNESS_RAMP_GRAY = list(LIGHTNESS_RAMP_HUES)
LIGHTNESS_RAMP_GRAY[0] = 0.9856
LIGHTNESS_RAMP_GRAY[11] = 0.160

# =============================================================================
# VARIANT DEFINITIONS
# Indices are based on the accepted "Final Proposal" table.
# =============================================================================
VARIANTS_CONFIG = {
    # High-Contrast Dark
    "sknt": {
        "bg_family": "gray",
        "bg_idx": 11,
        "fg_family": "gray",
        "fg_idx": 0,
        "normal_idx": 2,
        "bright_idx": 4,
    },
    # High-Contrast Light
    "sxbx": {
        "bg_family": "gray",
        "bg_idx": 0,
        "fg_family": "gray",
        "fg_idx": 11,
        "normal_idx": 7,
        "bright_idx": 9,
    },
    # Mid-Contrast Dark
    "rpls": {
        "bg_family": "gray",
        "bg_idx": 9,
        "fg_family": "gray",
        "fg_idx": 2,
        "normal_idx": 3,
        "bright_idx": 5,
    },
    # Mid-Contrast Light
    "zrdn": {
        "bg_family": "gray",
        "bg_idx": 2,
        "fg_family": "gray",
        "fg_idx": 9,
        "normal_idx": 6,
        "bright_idx": 8,
    },
    # Low-Contrast Dark
    "xybr": {
        "bg_family": "green",
        "bg_idx": 8,
        "fg_family": "green",
        "fg_idx": 3,
        "normal_idx": 4,
        "bright_idx": 6,
    },
    # Low-Contrast Light
    "kxxn": {
        "bg_family": "green",
        "bg_idx": 3,
        "fg_family": "green",
        "fg_idx": 8,
        "normal_idx": 5,
        "bright_idx": 7,
    },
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

# =============================================================================
# DATA GENERATION
# =============================================================================


def generate_macro_palette():
    """Calculates all 108 colors and returns them in a structured dictionary."""
    palette = {}
    for family in COLOR_FAMILIES:
        palette[family] = []
        for i in range(12):
            l, c, raw_hue = 0, 0, 0
            if family == "gray":
                l, c, raw_hue = LIGHTNESS_RAMP_GRAY[i], 0.012, HUES["green"]
            else:
                l, c, raw_hue = (
                    LIGHTNESS_RAMP_HUES[i],
                    CHROMA_RAMP_HUES[i],
                    HUES[family],
                )

            palette[family].append(
                {
                    "lch": {"l": l, "c": c, "h": raw_hue},
                    "hex": Color("oklch", [l, c, raw_hue])
                    .convert("srgb")
                    .to_string(hex=True),
                }
            )
    return palette


def generate_alacritty_palette(config, macro_palette):
    """Generates an Alacritty theme by looking up colors in the macro-palette."""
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


# =============================================================================
# OUTPUT FORMATTERS
# =============================================================================


def format_as_text(palette):
    """Formats the 108-color macro-palette as a plain text table."""
    output = ["## rsdx-rngr Full Macro-Palette Verification ##\n"]
    for family, shades in palette.items():
        output.append(f"--- {family} ---")
        for i, color in enumerate(shades):
            shade_name = f"{family}{i * 100:04d}"
            l_str = f"L:{color['lch']['l']:.4f}"
            c_str = f"C:{color['lch']['c']:.3f}"
            h_str = f"H:{color['lch']['h'] % 360}"
            output.append(
                f"{shade_name:<12} {l_str:<12} {c_str:<11} {h_str:<7} ->  {color['hex']}"
            )
        output.append("")
    return "\n".join(output)


def format_as_alacritty_toml(palette, variant_name):
    """Formats a palette into the Alacritty TOML string format."""
    return f'''# rsdx-rngr color system
# variant: {variant_name}

[colors.primary]
background = "{palette["primary_background"]}"
foreground = "{palette["primary_foreground"]}"

[colors.normal]
black   = "{palette["normal_black"]}"
red     = "{palette["normal_red"]}"
green   = "{palette["normal_green"]}"
yellow  = "{palette["normal_yellow"]}"
blue    = "{palette["normal_blue"]}"
magenta = "{palette["normal_magenta"]}"
cyan    = "{palette["normal_cyan"]}"
white   = "{palette["normal_white"]}"

[colors.bright]
black   = "{palette["bright_black"]}"
red     = "{palette["bright_red"]}"
green   = "{palette["bright_green"]}"
yellow  = "{palette["bright_yellow"]}"
blue    = "{palette["bright_blue"]}"
magenta = "{palette["bright_magenta"]}"
cyan    = "{palette["bright_cyan"]}"
white   = "{palette["bright_white"]}"
'''


# =============================================================================
# MAIN EXECUTION
# =============================================================================


def main():
    parser = argparse.ArgumentParser(description="Generate rsdx-rngr theme files.")
    parser.add_argument(
        "-f",
        "--format",
        choices=["text", "alacritty"],
        default="text",
        help="The output format to generate (default: text).",
    )
    args = parser.parse_args()

    macro_palette = generate_macro_palette()

    if args.format == "text":
        output_content = format_as_text(macro_palette)
        print(output_content)

    elif args.format == "alacritty":
        output_dir = os.path.join("dist", "alacritty")
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        for name, config in VARIANTS_CONFIG.items():
            print(f"🎨 Generating Alacritty theme for: {name}")
            alacritty_palette = generate_alacritty_palette(config, macro_palette)
            toml_content = format_as_alacritty_toml(alacritty_palette, name)
            output_path = os.path.join(output_dir, f"rsdx-rngr-{name}.toml")
            with open(output_path, "w") as f:
                f.write(toml_content)

        print(f"\n✅ Success! All 6 Alacritty themes generated in '{output_dir}/'")


if __name__ == "__main__":
    main()
