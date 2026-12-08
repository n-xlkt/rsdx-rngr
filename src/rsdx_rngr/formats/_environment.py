"""The Jinja environment that every adapter renders through."""

from jinja2 import Environment, PackageLoader

from rsdx_rngr.core.generation import System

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


_ENVIRONMENT.filters["rgb"] = _rgb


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
