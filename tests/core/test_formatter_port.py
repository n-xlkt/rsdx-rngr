"""Every adapter satisfies the Formatter port.

`ty` is a beta checker. This runtime check covers a gap in its conformance with
the typing specification.
"""

import pytest

from rsdx_rngr.cli import FORMATTERS
from rsdx_rngr.formats.base import Formatter


@pytest.mark.parametrize("name", sorted(FORMATTERS))
def test_each_adapter_satisfies_the_port(name: str) -> None:
    assert isinstance(FORMATTERS[name], Formatter)


@pytest.mark.parametrize("name", sorted(FORMATTERS))
def test_each_adapter_registers_under_its_own_name(name: str) -> None:
    assert name == FORMATTERS[name].NAME


@pytest.mark.parametrize("name", sorted(FORMATTERS))
def test_each_extension_starts_with_a_dot(name: str) -> None:
    assert FORMATTERS[name].EXTENSION.startswith(".")
