"""Contract for Budget: the most cents a category may take in one month.

Build signature: tally.budget._impl.build(store: Store, budgets: dict[str, int]) -> Budget
"""
from typing import Protocol


class Budget(Protocol):
    """Compares a month with the budgets."""

    def left(self, month: str, category: str) -> int:
        """BUD-1: the cents left, below nothing once passed. BUD-2: a category with no budget raises KeyError."""

    def passed(self, month: str) -> list[str]:
        """BUD-3: the categories whose budget is passed, sorted."""
