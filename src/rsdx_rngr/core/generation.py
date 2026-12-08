"""Derivation of the macro palette, the per-variant reductions, and the roles."""

from typing import TypedDict

from coloraide import Color

from rsdx_rngr import rules
from rsdx_rngr.names import SWATCH_NAMES
from rsdx_rngr.usage import USAGE

GRAY_CHROMA = 0.012
ANSI_CHROMATIC_NAMES = ("red", "green", "yellow", "blue", "magenta", "cyan")
SCHEMA_VERSION = 2


class Swatch(TypedDict):
    """One color of the macro palette."""

    shade: str
    hex: str
    name: str
    oklch: tuple[float, float, float]


class RoleSwatch(TypedDict):
    """The swatch that one structural role selects."""

    family: str
    shade: str
    hex: str
    name: str


class UsageSwatch(TypedDict):
    """The color that one element of the usage guide takes."""

    color: str
    hex: str


class Variant(TypedDict):
    """Everything a port needs for one variant."""

    config: rules.VariantConfig
    terminal: dict[str, str]
    roles: dict[str, RoleSwatch]
    accents: dict[str, dict[str, str]]
    usage: dict[str, UsageSwatch]


class System(TypedDict):
    """The whole color system, the one payload that every adapter receives."""

    schema_version: int
    families: list[str]
    palette: dict[str, list[Swatch]]
    variants: dict[str, Variant]
    default: str
    aliases: dict[str, str]


type MacroPalette = dict[str, list[Swatch]]
type VariantPalette = dict[str, str]


def swatch_coordinates(family: str, index: int) -> tuple[float, float, float]:
    """Return the OKLCH lightness, chroma, and hue the rules give one swatch."""
    if family == "gray":
        return (
            rules.LIGHTNESS_RAMP_GRAY[index],
            GRAY_CHROMA,
            float(rules.HUES["green"]),
        )
    return (
        rules.LIGHTNESS_RAMP_HUES[index],
        rules.CHROMA_RAMP_HUES[index],
        float(rules.HUES[family]),
    )


def swatch_color(family: str, index: int) -> Color:
    """Return the OKLCH color the rules specify for one swatch."""
    return Color("oklch", list(swatch_coordinates(family, index)))


def generate_macro_palette() -> MacroPalette:
    """Return all 108 colors, keyed by family."""
    return {
        family: [
            {
                "shade": f"{index * 100:04d}",
                "hex": swatch_color(family, index).convert("srgb").to_string(hex=True),
                "name": SWATCH_NAMES[family][index],
                "oklch": swatch_coordinates(family, index),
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


def _clamp(index: int) -> int:
    """Hold a shade index inside the ramp."""
    return max(0, min(rules.LAST_SHADE, index))


def generate_roles(
    config: rules.VariantConfig, macro_palette: MacroPalette
) -> dict[str, RoleSwatch]:
    """Return the 10 structural roles for one variant.

    Each role steps away from the background by a fixed offset. The polarity
    gives the sign of the step, so a light variant needs no special case.
    """
    step = -1 if config["polarity"] == "dark" else 1
    bg_family, fg_family = config["bg_family"], config["fg_family"]
    bg_idx, fg_idx = config["bg_idx"], config["fg_idx"]
    normal_idx = config["normal_idx"]

    positions = {
        "bg": (bg_family, bg_idx),
        "deeper_bg": (bg_family, _clamp(bg_idx - step)),
        "subtle_bg": (bg_family, _clamp(bg_idx + step)),
        "gutter": (bg_family, _clamp(bg_idx + 2 * step)),
        "conceal": (bg_family, _clamp(bg_idx + 3 * step)),
        # comment and muted_fg stay gray whatever the background family holds.
        # They are safe on the background only. Panel text needs dim_fg.
        "comment": ("gray", normal_idx),
        "muted_fg": ("gray", _clamp(normal_idx + step)),
        "dim_fg": (fg_family, _clamp(fg_idx - step)),
        "fg": (fg_family, fg_idx),
        "bright_fg": (fg_family, _clamp(fg_idx + step)),
    }
    return {
        role: {
            "family": family,
            "shade": macro_palette[family][index]["shade"],
            "hex": macro_palette[family][index]["hex"],
            "name": macro_palette[family][index]["name"],
        }
        for role, (family, index) in positions.items()
    }


def generate_accents(
    config: rules.VariantConfig, macro_palette: MacroPalette
) -> dict[str, dict[str, str]]:
    """Return four accent tiers, each with one hex color per family.

    `normal` and `bright` sit at the accent indices. `soft` sits 1 step past
    `normal`, toward the background, for a quieter accent. `deep` sits at the
    gutter shade, so a tinted background reads at the same depth in every family.
    """
    step = -1 if config["polarity"] == "dark" else 1
    indices = {
        "normal": config["normal_idx"],
        "bright": config["bright_idx"],
        "soft": _clamp(config["normal_idx"] - step),
        "deep": _clamp(config["bg_idx"] + 2 * step),
    }
    return {
        tier: {family: shades[index]["hex"] for family, shades in macro_palette.items()}
        for tier, index in indices.items()
    }


def generate_usage(
    roles: dict[str, RoleSwatch], accents: dict[str, dict[str, str]]
) -> dict[str, UsageSwatch]:
    """Return the color of each element in the usage guide for one variant.

    A row names a role, such as `comment`, or a tier and a family, such as
    `normal green`. An unknown name raises KeyError.
    """

    def resolve(color: str) -> str:
        if color in roles:
            return roles[color]["hex"]
        tier, family = color.split(" ")
        return accents[tier][family]

    return {
        use.slot: {"color": use.color, "hex": resolve(use.color)}
        for section in USAGE.values()
        for use in section
    }


def build_system() -> System:
    """Return the whole system: the palette, and each variant with its roles."""
    macro_palette = generate_macro_palette()
    variants: dict[str, Variant] = {}
    for codename, config in rules.VARIANTS_CONFIG.items():
        roles = generate_roles(config, macro_palette)
        accents = generate_accents(config, macro_palette)
        variants[codename] = {
            "config": config,
            "terminal": generate_variant_palette(config, macro_palette),
            "roles": roles,
            "accents": accents,
            "usage": generate_usage(roles, accents),
        }
    return {
        "schema_version": SCHEMA_VERSION,
        "families": list(rules.COLOR_FAMILIES),
        "palette": macro_palette,
        "variants": variants,
        "default": rules.DEFAULT_VARIANT,
        "aliases": dict(rules.VARIANT_ALIASES),
    }
