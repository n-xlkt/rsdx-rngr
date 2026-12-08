"""Every port follows the usage guide, docs/usage.md.

A drawing port reads each element color from a row of the guide, and it lists
the rows that it does not map. A new row thus fails these tests until each port
maps it or lists it. An exporting port carries every row, so that a port outside
this repository, such as rsdx-rngr.nvim, can hold itself to the guide.
"""

import json
import re
from importlib.resources import files

import pytest

from rsdx_rngr.cli import FORMATTERS
from rsdx_rngr.core import generation
from rsdx_rngr.formats import (
    _environment,
    alacritty,
    ghostty,
    macchina,
    obsidian,
    publish,
    slack,
    zathura,
)
from rsdx_rngr.usage import USAGE, rows

SYSTEM = generation.build_system()
SLOTS = {use.slot for use in rows()}
SECTIONS = {
    name: {use.slot for use in uses}
    for groups in USAGE.values()
    for name, uses in groups.items()
}
DRAWING = {
    port.NAME: port
    for port in (alacritty, ghostty, macchina, obsidian, publish, slack, zathura)
}
EXPORTING = {"chips", "json", "nvim"}
TEMPLATES = files("rsdx_rngr") / "templates"


def _unmapped(names: frozenset[str]) -> set[str]:
    """Return the slots that a port lists, with each section name expanded."""
    slots: set[str] = set()
    for name in names:
        slots |= SECTIONS.get(name, {name})
    return slots


def test_each_port_draws_or_exports() -> None:
    assert set(DRAWING) | EXPORTING == set(FORMATTERS)
    assert not set(DRAWING) & EXPORTING


@pytest.mark.parametrize("name", sorted(DRAWING))
def test_each_unmapped_entry_names_a_row_or_a_section(name: str) -> None:
    for entry in DRAWING[name].UNMAPPED:
        assert entry in SLOTS or entry in SECTIONS, entry


@pytest.mark.parametrize("name", sorted(DRAWING))
def test_each_drawing_port_maps_each_row_or_lists_it(name: str) -> None:
    port = DRAWING[name]
    read = _environment.rows_read(lambda: port.render(SYSTEM))
    unmapped = _unmapped(port.UNMAPPED)
    assert read & unmapped == set()
    assert SLOTS - read - unmapped == set()


@pytest.mark.parametrize(
    "template",
    [
        "alacritty.toml.j2",
        "ghostty.j2",
        "macchina.toml.j2",
        "slack.txt.j2",
        "zathura.j2",
    ],
)
def test_a_drawing_template_reads_no_role_or_accent_directly(template: str) -> None:
    text = (TEMPLATES / template).read_text()
    assert "variant.roles" not in text
    assert "variant.accents" not in text


@pytest.mark.parametrize(
    "template", ["_scheme.css.j2", "obsidian.css.j2", "publish.css.j2"]
)
def test_a_minimal_template_reads_tokens_through_rows_only(template: str) -> None:
    # Only the Minimal palette names and hue values read a token directly.
    alias = re.compile(r"\s*--(color-[a-z]+(-rgb)?|base-[hsl]|accent-[hsl]):")
    for line in (TEMPLATES / "minimal" / template).read_text().splitlines():
        if "var(--rsdx-" in line:
            assert alias.match(line), line


def test_the_json_export_carries_every_row() -> None:
    palette = json.loads(FORMATTERS["json"].render(SYSTEM)["palette.json"])
    for variant in palette["variants"].values():
        assert set(variant["usage"]) == SLOTS


@pytest.mark.parametrize("name", ["chips", "nvim"])
def test_each_other_export_names_every_row(name: str) -> None:
    text = "".join(FORMATTERS[name].render(SYSTEM).values())
    for use in rows():
        assert use.slot in text or use.element in text, use.slot
