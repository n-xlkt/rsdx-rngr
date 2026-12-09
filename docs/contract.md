# Contract

What a consumer can depend on. A change to a stable item is a breaking change.

This document has priority. Where another document states one of these facts
differently, this document wins.

## Families and shades

- 9 families: `gray`, `red`, `orange`, `yellow`, `green`, `cyan`, `blue`,
  `magenta`, `pink`.
- 12 shades in each family.
- Index 0 is the lightest. Index 11 is the darkest.
- The shade label is the index times 100, in four digits: `0000` to `1100`.

## Variants

| Codename | Contrast | Polarity | Background | Foreground |
| --- | --- | --- | --- | --- |
| `sknt` | high | dark | `gray1100` `#0b0f0a` | `gray0000` |
| `sxbx` | high | light | `gray0000` `#f6fcf5` | `gray1100` |
| `rpls` | mid | dark | `gray0900` `#262a25` | `gray0200` |
| `zrdn` | mid | light | `gray0200` `#d3d9d2` | `gray0900` |
| `xybr` | low | dark | `green0800` `#273823` | `green0300` |
| `kxxn` | low | light | `green0300` `#bcd2b7` | `green0800` |

- `rpls` is the default.
- A codename keeps its meaning.
- Publish the two axes with the codename. A reader cannot infer them.

| Alias | Target |
| --- | --- |
| `rsdx-rngr-dark` | `rpls` |
| `rsdx-rngr-light` | `zrdn` |

## Swatch names

- All 108 swatches carry a name, such as `bonemeal`, `ranger`, `reseda`, and
  `abyssal rift`.
- The factory owns the names. `src/rsdx_rngr/names.py` records each name once.
- The JSON export carries the names.
- A rename breaks every consumer.

## Roles

Each variant has 10 structural roles. Each role steps away from the variant
background. The polarity gives the sign of each step.

| Role | Shade |
| --- | --- |
| `bg` | the background |
| `deeper_bg` | 1 step toward the background end |
| `subtle_bg` | 1 step toward the foreground |
| `gutter` | 2 steps toward the foreground |
| `conceal` | 3 steps toward the foreground |
| `comment` | the normal accent index, always gray |
| `muted_fg` | 1 step past `comment` |
| `dim_fg` | 1 step short of the foreground |
| `fg` | the foreground |
| `bright_fg` | 1 step past the foreground |

- `comment` and `muted_fg` stay gray in every variant. Use them on `bg` only.
  Text on a panel needs `dim_fg` or more contrast.
- A step past the end of the ramp stops at the last shade.

## The JSON export

- The path is `dist/json/palette.json`.
- The file holds `schema_version`, `families`, `palette`, `variants`, `default`,
  and `aliases`.
- Each swatch holds its `shade`, `hex`, `name`, and `oklch` coordinates.
- Each variant holds its `config`, its 16 `terminal` colors, its `roles`, its
  `accents`, and its `usage`.
- `accents` holds 4 tiers. Each tier gives one hex color for each family:
  - `normal` and `bright` sit at the accent indices.
  - `soft` sits 1 step past `normal`, toward the background.
  - `deep` sits at the `gutter` shade, for a tinted background.
- `usage` holds one entry for each row of [usage.md](usage.md): its `color`, as
  a role or a tier and a family, and its `hex` value.

## The CSS tokens

- The Obsidian snippet and the Publish block set `--rsdx-*` custom properties.
  Their values follow the selected variant.
- `--rsdx-<role>` gives each role. A hyphen replaces each underscore, as in
  `--rsdx-deeper-bg`.
- `--rsdx-<tier>-<family>` gives each accent, as in `--rsdx-normal-green`.
- `--rsdx-normal-<family>-rgb` gives the normal accent as 3 numbers for
  `rgba()`.
- The Minimal variables read these tokens. The other `--rsdx-*` tokens are for
  the Minimal mapping only. Do not use them.

## Invariants

A test holds each one.

| Invariant | Test |
| --- | --- |
| Both lightness ramps decrease at every step | `tests/core/test_rules.py` |
| The chroma ramp is symmetrical | `tests/core/test_rules.py` |
| The hue intervals mirror about one axis of the wheel | `tests/core/test_rules.py` |
| A light variant is the exact mirror of its dark partner | `tests/core/test_rules.py` |
| Paired variants share their accent offsets | `tests/core/test_rules.py` |
| The bright accent holds more contrast than the normal accent | `tests/core/test_rules.py` |
| Every accent sits between the background and the foreground | `tests/core/test_rules.py` |
| Every index addresses a real shade | `tests/core/test_rules.py` |
| Bright holds more contrast in all 8 ANSI slots | `tests/core/test_variant_palette.py` |
| ANSI black differs from ANSI white | `tests/core/test_variant_palette.py` |
| All 108 colors sit inside the sRGB gamut | `tests/core/test_palette.py` |
| The 108 values and names do not change | `tests/core/golden_macro_palette.txt` |
| Each name is unique | `tests/core/test_names.py` |
| A light variant mirrors the roles of its dark partner | `tests/core/test_roles.py` |
| `bg` and `fg` are the primary pair | `tests/core/test_roles.py` |

## Not stable

| Item | Reason |
| --- | --- |
| The 10 role names and offsets | The role set can change before `v1.0.0`. |
| The usage guide | Its rows record design choices, and they can change. |
| The `--rsdx-*` token names | They follow the role names. |
| The JSON export format | `schema_version` increases when the format changes. |
| Any `rsdx_rngr.*` import path | Consume the JSON export or the generated files. |
| The exact hex values | A ramp change moves them. |

No port reaches `v1.0.0` before the contrast audit passes.
