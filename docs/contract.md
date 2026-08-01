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
- The factory owns the names. Every export carries them.
- One file records each name. A rename breaks every consumer.

## Invariants

A test holds each one.

| Invariant | Test |
| --- | --- |
| Both lightness ramps decrease at every step | `tests/core/test_rules.py` |
| The chroma ramp is symmetrical | `tests/core/test_rules.py` |
| A light variant is the exact mirror of its dark partner | `tests/core/test_rules.py` |
| Paired variants share their accent offsets | `tests/core/test_rules.py` |
| The bright accent holds more contrast than the normal accent | `tests/core/test_rules.py` |
| Every accent sits between the background and the foreground | `tests/core/test_rules.py` |
| Every index addresses a real shade | `tests/core/test_rules.py` |
| Bright holds more contrast in all 8 ANSI slots | `tests/core/test_variant_palette.py` |
| ANSI black differs from ANSI white | `tests/core/test_variant_palette.py` |
| All 108 colors sit inside the sRGB gamut | `tests/core/test_palette.py` |
| The 108 values do not change | `tests/core/golden_macro_palette.txt` |

## Not stable

| Item | Reason |
| --- | --- |
| The 10 role names | The factory does not own them. |
| The JSON export format | The version field becomes the contract. |
| Any `rsdx_rngr.*` import path | Consume the JSON export or the generated files. |
| The exact hex values | A ramp change moves them. |

No port reaches `v1.0.0` before the contrast audit passes.
