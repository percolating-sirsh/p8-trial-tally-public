"""Contract for Report: the month summed by category.

Build signature: tally.report._impl.build(store: Store, categories: Categories, budget: Budget) -> Report
"""
from typing import Protocol


class Report(Protocol):
    """Writes the month as text."""

    def month(self, month: str) -> str:
        """REP-1: one line for each category with an entry, then a total. REP-2: a passed budget is marked."""
