"""The port that every output adapter implements."""

from typing import Protocol, runtime_checkable

from rsdx_rngr.core.generation import System


@runtime_checkable
class Formatter(Protocol):
    """Render the whole color system into the files of one target format.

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

    def render(self, system: System) -> dict[str, str]:
        """Return the content of each output file, keyed by its file name."""
        ...
