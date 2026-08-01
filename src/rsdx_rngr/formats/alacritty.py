"""Render a variant palette as an Alacritty TOML color block."""

from jinja2 import Environment, PackageLoader

NAME = "alacritty"
EXTENSION = ".toml"

# S701 wants autoescape on. That rule targets HTML. This template emits TOML,
# where HTML escaping corrupts the output: a `&` in a comment becomes `&amp;`.
# The only values the template receives are hex colors the factory generates.
_ENVIRONMENT = Environment(
    loader=PackageLoader("rsdx_rngr", "templates"),
    autoescape=False,  # noqa: S701
    keep_trailing_newline=True,
)


def render(variant_name: str, palette: dict[str, str]) -> str:
    """Return the Alacritty file content for one variant."""
    template = _ENVIRONMENT.get_template("alacritty.toml.j2")
    return template.render(variant_name=variant_name, palette=palette)
