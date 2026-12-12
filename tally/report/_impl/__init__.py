"""Report: the month as lines of text."""
from tally.budget.interface import Budget
from tally.categories.interface import Categories
from tally.report.interface import Report
from tally.store.interface import Store


def money(cents: int) -> str:
    """Whole cents as a person writes them."""
    return "%d.%02d" % divmod(cents, 100)


class TextReport:
    """Writes a line for each category."""

    def __init__(self, store: Store, categories: Categories, budget: Budget) -> None:
        self.store = store
        self.categories = categories
        self.budget = budget

    def month(self, month: str) -> str:
        """The lines, then the total."""
        entries, passed = self.store.month(month), self.budget.passed(month)
        lines = []
        for name in self.categories.names():
            cents = sum(e.cents for e in entries if e.category == name)
            if cents:
                lines.append("%s %s%s" % (name, money(cents), " over budget" if name in passed else ""))
        return "\n".join(lines + ["total " + money(sum(e.cents for e in entries))])


def build(store: Store, categories: Categories, budget: Budget) -> Report:
    """A report over these parts."""
    return TextReport(store, categories, budget)
