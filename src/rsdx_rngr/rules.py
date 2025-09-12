# src/rsdx_rngr/rules.py
# programmatic rules for the rsdx-rngr color system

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

# --- 5. Variant & Constant Definitions ---
VARIANTS_CONFIG = {
    "sknt": {
        "bg_family": "gray",
        "bg_idx": 11,
        "fg_family": "gray",
        "fg_idx": 0,
        "normal_idx": 4,
        "bright_idx": 2,
    },
    "sxbx": {
        "bg_family": "gray",
        "bg_idx": 0,
        "fg_family": "gray",
        "fg_idx": 11,
        "normal_idx": 9,
        "bright_idx": 7,
    },
    "rpls": {
        "bg_family": "gray",
        "bg_idx": 9,
        "fg_family": "gray",
        "fg_idx": 2,
        "normal_idx": 5,
        "bright_idx": 3,
    },
    "zrdn": {
        "bg_family": "gray",
        "bg_idx": 2,
        "fg_family": "gray",
        "fg_idx": 9,
        "normal_idx": 6,
        "bright_idx": 8,
    },
    "xybr": {
        "bg_family": "green",
        "bg_idx": 8,
        "fg_family": "green",
        "fg_idx": 3,
        "normal_idx": 6,
        "bright_idx": 4,
    },
    "kxxn": {
        "bg_family": "green",
        "bg_idx": 3,
        "fg_family": "green",
        "fg_idx": 8,
        "normal_idx": 7,
        "bright_idx": 5,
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
