"""Contract tests for Cli. Each docstring starts with the clause it tests."""
import pytest

from fakes.budget import FakeBudget
from fakes.categories import FakeCategories
from fakes.report import FakeReport
from fakes.store import FakeStore
from tally.store.interface import Entry
from tests.util import real


def run(store: FakeStore, *argv: str) -> tuple[int, str]:
    """One command against the fakes."""
    return real("cli")(store, FakeCategories(), FakeBudget(), FakeReport()).run(list(argv))


def test_add() -> None:
    """CLI-1: add keeps the entry in whole cents."""
    store = FakeStore()
    assert run(store, "add", "2026-01-02", "12.5", "Food", "lunch")[0] == 0
    assert store.kept == [Entry("2026-01-02", 1250, "food", "lunch")]


def test_report() -> None:
    """CLI-2: report prints the report."""
    assert run(FakeStore(), "report", "2026-01") == (0, "report of 2026-01")


@pytest.mark.parametrize("argv", [["2026-13-02", "1", "food"], ["2026-01-02", "x", "food"], ["2026-01-02", "1.005", "food"],
                                  ["2026-01-02", "1", "fod"], ["2026-01-02", "-1", "food"]])
def test_bad_line(argv: list[str]) -> None:
    """CLI-3: a bad line is refused and nothing is kept."""
    store = FakeStore()
    code, reason = run(store, "add", *argv)
    assert code == 2 and reason and store.kept == []
