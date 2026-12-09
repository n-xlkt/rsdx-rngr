# Design principles

Why the colors look as they do. [contract.md](contract.md) states the
guarantees. [../ARCHITECTURE.md](../ARCHITECTURE.md) states the structure.

## Rules, not values

The system holds no hand-picked value. Three rules give 9 families of 12 shades
in OKLCH.

| Rule | Form | Detail |
| --- | --- | --- |
| Hue chain | each hue sits a fixed interval below the last | green starts at 140; the interval is 44 degrees, and 52 between magenta and blue |
| Lightness ramp | a running total | starts at 96; deltas `-4 -4 -4 -8 -12 -12 -12 -8 -4 -4 -4` |
| Chroma ramp | symmetrical | rises to 0.060 at the middle, falls to 0.016 at both ends |

- Small lightness steps at the ends separate the light and the dark tones.
- Large lightness steps in the middle keep the mid tones apart.
- High chroma at an end looks artificial. The ramp therefore drops it there.
- The hue intervals mirror about the step from magenta to blue. That step is
  the widest, so magenta does not drift toward blue.

## Why OKLCH

- Equal steps in lightness look equal to the eye.
- Three usable contrast tiers need that property.
- OKLCH is therefore the primary form. Hex is a conversion.

| Target | Form | Reason |
| --- | --- | --- |
| Terminals, Neovim | hex | They accept nothing else. |
| CSS: Obsidian, the site, VS Code | `oklch()`, with a hex fallback | Keeps the wide-gamut value on a P3 display. |

## Gray

Gray uses the same lightness ramp, with wider ends: 0.9856 and 0.160. It holds
the primary background and foreground pair, so it needs more range than an
accent family.

## Two axes

Six variants come from two decisions.

```mermaid
flowchart LR
    H["high<br/>inset 0"] --> sknt & sxbx
    M["mid<br/>inset 2"] --> rpls & zrdn
    L["low<br/>inset 3"] --> xybr & kxxn
    sknt["sknt · dark"]
    sxbx["sxbx · light"]
    rpls["rpls · dark"]
    zrdn["zrdn · light"]
    xybr["xybr · dark"]
    kxxn["kxxn · light"]
```

- Contrast sets the inset of the primary pair from the ends of the ramp.
- Polarity picks the end that holds the background.
- A light variant is the exact mirror of its dark partner.

`rules.py` calculates the variant table. It stores no index, so it cannot
hold a transposed pair.

## Accents

- The normal accent sits a set depth from the background, toward the
  foreground. [../ARCHITECTURE.md](../ARCHITECTURE.md) gives the depths.
- Each tier puts the normal accent on the middle pair of the ramp: shade 0600
  in a light variant, 0500 in a dark one. The tiers differ only in their
  primary pair. The light accents stay light enough to keep their color.
- The bright accent sits one step further out.
- The polarity gives the sign. Bright therefore holds more contrast than normal
  in both polarities, with no special case.

The low tier must not use a depth of 2. At that depth the normal and the bright
indices add to 11. The mirrored ANSI tier then lands on the normal index, and
black takes the color of white.

## Black and white

- The tier nearer the foreground keeps the accent indices.
- The opposite tier mirrors them across the ramp, and swaps normal for bright.
- Without the mirror, one end becomes the same color as the background.

## Chromatic backgrounds

`xybr` and `kxxn` take the background from green, not gray. The low-contrast
tier suits this. A tinted background at high contrast fights the accents.

## Gamut

- The conversion to hex clips without warning.
- A color outside the gamut loses hue and chroma, and stops matching its own
  coordinates.
- A test therefore holds all 108 colors inside the sRGB gamut.

## Accessibility

| Standard | Use | Reason |
| --- | --- | --- |
| WCAG 2.1 | the gate | A citable standard. |
| APCA | advisory only | The WCAG 3 working drafts dropped it in 2023. WCAG 3.0 reaches Recommendation in late 2029 at the earliest. |

Report the APCA number. Do not claim conformance with it.
