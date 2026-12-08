"""The Jinja environment that every adapter renders through."""

from jinja2 import Environment, PackageLoader

# S701 wants autoescape on. That rule targets HTML. No adapter emits HTML, and
# escaping corrupts the formats that do exist: a `&` in a TOML comment becomes
# `&amp;`. The only values a template receives are hex colors the factory
# generates.
_ENVIRONMENT = Environment(
    loader=PackageLoader("rsdx_rngr", "templates"),
    autoescape=False,  # noqa: S701
    keep_trailing_newline=True,
)


def render(template_name: str, variant_name: str, palette: dict[str, str]) -> str:
    """Return one rendered template."""
    template = _ENVIRONMENT.get_template(template_name)
    return template.render(variant_name=variant_name, palette=palette)
