"""Contract for Store: the entries in a file on the person's own machine. Revision 72.

Build signature: tally.store._impl.build(path: str) -> Store
"""
from typing import NamedTuple, Protocol


class Entry(NamedTuple):
    """One thing the person spent money on. The day is YYYY-MM-DD and the money is whole cents."""

    day: str
    cents: int
    category: str
    note: str


class Store(Protocol):
    """Keeps every entry."""

    def add(self, entry: Entry) -> None:
        """STO-1: an added entry is in the file. STO-2: an entry of no cents or fewer raises ValueError."""

    def month(self, month: str) -> list[Entry]:
        """STO-3: the entries of a YYYY-MM month, in order of day."""
