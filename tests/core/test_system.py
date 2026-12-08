"""The system payload holds the palette and every variant, and survives JSON."""

import json

import pytest

from rsdx_rngr import rules
from rsdx_rngr.core import generation

SYSTEM = generation.build_system()
CODENAMES = list(rules.VARIANTS_CONFIG)


def test_the_payload_carries_a_schema_version() -> None:
    assert SYSTEM["schema_version"] == generation.SCHEMA_VERSION


def test_the_families_keep_their_order() -> None:
    assert SYSTEM["families"] == rules.COLOR_FAMILIES
    assert list(SYSTEM["palette"]) == rules.COLOR_FAMILIES


def test_every_variant_is_present() -> None:
    assert list(SYSTEM["variants"]) == CODENAMES


@pytest.mark.parametrize("codename", CODENAMES)
def test_each_variant_holds_its_reductions(codename: str) -> None:
    config = rules.VARIANTS_CONFIG[codename]
    variant = SYSTEM["variants"][codename]
    palette = SYSTEM["palette"]
    assert variant["config"] == config
    assert variant["terminal"] == generation.generate_variant_palette(config, palette)
    assert variant["roles"] == generation.generate_roles(config, palette)
    assert variant["accents"] == generation.generate_accents(config, palette)


def test_the_default_and_the_aliases_name_real_variants() -> None:
    assert SYSTEM["default"] in SYSTEM["variants"]
    assert set(SYSTEM["aliases"].values()) <= set(SYSTEM["variants"])


def test_every_swatch_records_the_coordinates_of_its_rule() -> None:
    for family, shades in SYSTEM["palette"].items():
        for index, swatch in enumerate(shades):
            assert swatch["oklch"] == generation.swatch_coordinates(family, index)


def test_the_payload_survives_a_json_round_trip() -> None:
    assert json.loads(json.dumps(SYSTEM)) == json.loads(json.dumps(SYSTEM, indent=2))
