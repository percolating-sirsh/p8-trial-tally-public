"""Fake Store in memory."""
from tally.store.interface import Entry


class FakeStore:
    """Keeps entries in a list."""

    def __init__(self) -> None:
        self.kept: list[Entry] = []

    def add(self, entry: Entry) -> None:
        """Keep it, or refuse it."""
        if entry.cents <= 0:
            raise ValueError("cents")
        self.kept.append(entry)

    def month(self, month: str) -> list[Entry]:
        """The entries of a month."""
        return sorted(e for e in self.kept if e.day.startswith(month))
