"""Every adapter satisfies the Formatter port.

`ty` is a beta checker. This runtime check covers a gap in its conformance with
the typing specification.
"""

import pytest

from rsdx_rngr.cli import FORMATTERS
from rsdx_rngr.core import generation
from rsdx_rngr.formats.base import Formatter

SYSTEM = generation.build_system()


@pytest.mark.parametrize("name", sorted(FORMATTERS))
def test_each_adapter_satisfies_the_port(name: str) -> None:
    assert isinstance(FORMATTERS[name], Formatter)


@pytest.mark.parametrize("name", sorted(FORMATTERS))
def test_each_adapter_registers_under_its_own_name(name: str) -> None:
    assert name == FORMATTERS[name].NAME


@pytest.mark.parametrize("name", sorted(FORMATTERS))
def test_each_adapter_renders_named_files_that_end_in_a_newline(name: str) -> None:
    files = FORMATTERS[name].render(SYSTEM)
    assert files
    for file_name, content in files.items():
        assert file_name
        assert "/" not in file_name
        assert content.endswith("\n")
