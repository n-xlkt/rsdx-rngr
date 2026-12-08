"""The Jinja environment that every adapter renders through."""

import colorsys
from collections.abc import Callable
from contextvars import ContextVar
from typing import Any

from jinja2 import Environment, PackageLoader, pass_context
from jinja2.runtime import Context

from rsdx_rngr.core.generation import System
from rsdx_rngr.usage import rows

# S701 wants autoescape on. That rule targets HTML. No adapter emits HTML, and
# escaping corrupts the formats that do exist: a `&` in a TOML comment becomes
# `&amp;`. The only values a template receives are colors and names the factory
# generates.
_ENVIRONMENT = Environment(
    loader=PackageLoader("rsdx_rngr", "templates"),
    autoescape=False,  # noqa: S701
    keep_trailing_newline=True,
)


def _rgb(hex_color: str) -> str:
    """Return `#rrggbb` as `r,g,b`, for a format that wants rgba()."""
    return ",".join(str(int(hex_color[i : i + 2], 16)) for i in (1, 3, 5))


def _hsl(hex_color: str) -> tuple[str, str, str]:
    """Return `#rrggbb` as Minimal's hue, saturation, and lightness strings."""
    red, green, blue = (int(hex_color[i : i + 2], 16) / 255 for i in (1, 3, 5))
    hue, lightness, saturation = colorsys.rgb_to_hls(red, green, blue)
    return (
        f"{round(hue * 360, 2):g}",
        f"{round(saturation * 100, 2):g}%",
        f"{round(lightness * 100, 2):g}%",
    )


def _oklch(coordinates: tuple[float, float, float]) -> str:
    """Return the OKLCH coordinates as a CSS `oklch()` value."""
    lightness, chroma, hue = coordinates
    return f"oklch({round(lightness * 100, 2):g}% {chroma:g} {hue % 360:g})"


# The color of each usage row, as a role or a tier and a family.
_USAGE = {use.slot: use.color for use in rows()}

# The rows that the templates read during one render. rows_read() collects them,
# so that a test can hold each port to the guide.
_ROWS_READ: ContextVar[set[str] | None] = ContextVar("rows_read", default=None)


def _read(slot: str) -> str:
    """Record that a template reads one row, and return the row's color name."""
    read = _ROWS_READ.get()
    if read is not None:
        read.add(slot)
    return _USAGE[slot]


def rows_read(render_port: Callable[[], object]) -> set[str]:
    """Return the slots of the rows that one call of `render_port` reads."""
    marker = _ROWS_READ.set(set())
    try:
        render_port()
        return _ROWS_READ.get() or set()
    finally:
        _ROWS_READ.reset(marker)


# Jinja runs a filter on a constant, such as `"text.body" | token`, once, when
# it compiles the template. A filter that takes the context runs at each render,
# so rows_read() sees the rows of every render.
@pass_context
def _token(_context: Context, slot: str) -> str:
    """Return the CSS token of one usage row, such as `var(--rsdx-normal-green)`.

    Each token follows the selected variant, so one mapping serves all six.
    """
    return f"var(--rsdx-{_read(slot).replace('_', '-').replace(' ', '-')})"


def _use(slot: str, variant: dict[str, Any], tier: str | None = None) -> str:
    """Return the hex value of one usage row in one variant.

    A format that cannot read a CSS token takes the value. With `tier`, the
    value is the row's family at that tier, for an element that the row's own
    tier does not suit, such as a translucent overlay.
    """
    color = _read(slot)
    if tier is None:
        return variant["usage"][slot]["hex"]
    family = color.split(" ")[-1]
    return variant["accents"][tier][family]


_ENVIRONMENT.filters["rgb"] = _rgb
_ENVIRONMENT.filters["hsl"] = _hsl
_ENVIRONMENT.filters["oklch"] = _oklch
_ENVIRONMENT.filters["token"] = _token
_ENVIRONMENT.filters["use"] = _use


def render(template_name: str, **context: object) -> str:
    """Return one rendered template."""
    return _ENVIRONMENT.get_template(template_name).render(**context)


def render_each_variant(
    template_name: str, extension: str, system: System
) -> dict[str, str]:
    """Return one file for each variant, named `rsdx-rngr-<codename><extension>`."""
    return {
        f"rsdx-rngr-{codename}{extension}": render(
            template_name,
            variant_name=codename,
            palette=variant["terminal"],
            variant=variant,
            system=system,
        )
        for codename, variant in system["variants"].items()
    }
