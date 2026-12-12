"""Budget: what a month took, against what it may take."""
from tally.budget.interface import Budget
from tally.store.interface import Store


class MonthBudget:
    """Sums the store each time it is asked."""

    def __init__(self, store: Store, budgets: dict[str, int]) -> None:
        self.store = store
        self.budgets = budgets

    def left(self, month: str, category: str) -> int:
        """The budget less what the month took."""
        took = sum(e.cents for e in self.store.month(month) if e.category == category)
        return self.budgets[category] - took

    def passed(self, month: str) -> list[str]:
        """Every budget with less than nothing left."""
        return sorted(c for c in self.budgets if self.left(month, c) < 0)


def build(store: Store, budgets: dict[str, int]) -> Budget:
    """The budgets over this store."""
    return MonthBudget(store, budgets)
