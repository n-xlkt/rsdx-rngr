"""The port that every output adapter implements."""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Formatter(Protocol):
    """Render one variant palette into the text of a target format.

    `ty` is 0.0.x, and its conformance with the typing specification still
    moves. `runtime_checkable` lets a test assert the same contract, so a gap
    in the checker cannot hide a broken adapter.
    """

    # Read-only, so that a module satisfies the port. A mutable attribute is
    # invariant, and a module cannot then be assigned to dict[str, Formatter].
    @property
    def NAME(self) -> str:  # noqa: N802
        """The format name, as the driver accepts it on the command line."""
        ...

    @property
    def EXTENSION(self) -> str:  # noqa: N802
        """The file extension, with its leading dot."""
        ...

    def render(self, variant_name: str, palette: dict[str, str]) -> str:
        """Return the file content for one variant."""
        ...
