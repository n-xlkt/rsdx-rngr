"""The publish output follows rule 8 of docs/usage.md: a rendered view.

A heading, a title, and a folder name are emphasis text on a site. They take a
neutral role and never a hue. The hue belongs to a source view.
"""

import re

import pytest

from rsdx_rngr.core import generation
from rsdx_rngr.formats import publish

SYSTEM = generation.build_system()
CSS = publish.render(SYSTEM)["rsdx-rngr-publish.css"]
FG = "var(--rsdx-fg)"
DIM_FG = "var(--rsdx-dim-fg)"
HUE = re.compile(r"var\(--rsdx-(normal|bright|soft|deep)-[a-z]+\)")

HEADING_AND_TITLE_VARIABLES = [
    *(f"--h{level}-color" for level in range(1, 7)),
    "--inline-title-color",
    "--page-title-color",
    "--site-name-color",
    "--component-title-color",
]


def _value(variable: str) -> str:
    """Return the value that the CSS gives one variable."""
    match = re.search(rf"^\s*{re.escape(variable)}: (.+);$", CSS, re.MULTILINE)
    assert match, variable
    return match.group(1)


@pytest.mark.parametrize("variable", HEADING_AND_TITLE_VARIABLES)
def test_a_heading_or_a_title_takes_fg(variable: str) -> None:
    assert _value(variable) == FG


@pytest.mark.parametrize("variable", HEADING_AND_TITLE_VARIABLES)
def test_a_heading_or_a_title_takes_no_hue(variable: str) -> None:
    assert not HUE.search(_value(variable))


def test_a_folder_name_in_the_navigation_takes_dim_fg() -> None:
    assert _value("--nav-parent-item-color") == DIM_FG


def test_a_link_under_the_pointer_keeps_its_hue() -> None:
    assert _value("--nav-item-color-hover") == "var(--rsdx-normal-blue)"
    assert _value("--site-name-color-hover") == "var(--rsdx-normal-blue)"
