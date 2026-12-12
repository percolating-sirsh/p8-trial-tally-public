"""Contract tests for Budget. Each docstring starts with the clause it tests."""
import pytest

from fakes.store import FakeStore
from tally.store.interface import Entry
from tests.util import real


def test_left() -> None:
    """BUD-1: what is left goes below nothing."""
    store = FakeStore()
    store.add(Entry("2026-01-02", 150, "food", ""))
    assert real("budget")(store, {"food": 100}).left("2026-01", "food") == -50


def test_no_budget() -> None:
    """BUD-2: a category with no budget raises KeyError."""
    with pytest.raises(KeyError):
        real("budget")(FakeStore(), {}).left("2026-01", "food")


def test_passed() -> None:
    """BUD-3: only a budget that is passed is named, and one just reached is not."""
    store = FakeStore()
    store.add(Entry("2026-01-02", 101, "food", ""))
    store.add(Entry("2026-01-02", 100, "rent", ""))
    assert real("budget")(store, {"rent": 100, "food": 100}).passed("2026-01") == ["food"]
