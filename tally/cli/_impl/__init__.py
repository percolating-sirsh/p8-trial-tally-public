"""Cli: one command, from words to a code and a text."""
import datetime
import re

from tally.budget.interface import Budget
from tally.categories.interface import Categories
from tally.cli.interface import Cli
from tally.report.interface import Report
from tally.store.interface import Entry, Store


def cents(text: str) -> int:
    """Whole cents from text such as 12.50. No float is involved."""
    if not re.fullmatch(r"[0-9]+(\.[0-9]{1,2})?", text):
        raise ValueError("%s is not money, write it like 12.50" % text)
    whole, _, part = text.partition(".")
    return int(whole) * 100 + int(part.ljust(2, "0"))


class TextCli:
    """Knows add and report."""

    def __init__(self, store: Store, categories: Categories, budget: Budget, report: Report) -> None:
        self.store = store
        self.categories = categories
        self.budget = budget
        self.report = report

    def add(self, day: str, money: str, category: str, *note: str) -> str:
        """Keep one entry, or raise ValueError with the reason."""
        datetime.datetime.strptime(day, "%Y-%m-%d")
        if not self.categories.known(category):
            raise ValueError("%s is not a category: %s" % (category, ", ".join(self.categories.names())))
        name = category.lower()
        self.store.add(Entry(day, cents(money), name, " ".join(note)))
        return "kept" + (", %s is over budget" % name if name in self.budget.passed(day[:7]) else "")

    def run(self, argv: list[str]) -> tuple[int, str]:
        """Run the command the first word names."""
        try:
            if argv[:1] == ["add"] and len(argv) >= 4:
                return 0, self.add(*argv[1:])
            if argv[:1] == ["report"] and len(argv) == 2:
                return 0, self.report.month(argv[1])
        except ValueError as reason:
            return 2, str(reason)
        return 2, "write: add DAY MONEY CATEGORY [NOTE] or: report MONTH"


def build(store: Store, categories: Categories, budget: Budget, report: Report) -> Cli:
    """The command line over these parts."""
    return TextCli(store, categories, budget, report)
