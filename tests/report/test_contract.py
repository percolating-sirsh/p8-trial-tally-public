"""Contract tests for Report. Each docstring starts with the clause it tests."""
from fakes.budget import FakeBudget
from fakes.categories import FakeCategories
from fakes.store import FakeStore
from tally.store.interface import Entry
from tests.util import real


def lines() -> list[str]:
    """The report of a month with two categories."""
    store = FakeStore()
    store.add(Entry("2026-01-02", 1250, "food", ""))
    store.add(Entry("2026-01-03", 5, "rent", ""))
    return real("report")(store, FakeCategories(), FakeBudget()).month("2026-01").splitlines()


def test_lines_and_total() -> None:
    """REP-1: a line for each category and then the total."""
    assert [line.split()[:2] for line in lines()] == [["food", "12.50"], ["rent", "0.05"], ["total", "12.55"]]


def test_passed_is_marked() -> None:
    """REP-2: only the passed budget is marked."""
    assert ["over budget" in line for line in lines()] == [True, False, False]
