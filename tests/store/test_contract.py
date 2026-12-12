"""Contract tests for Store. Each docstring starts with the clause it tests."""
from pathlib import Path

import pytest

from tally.store.interface import Entry
from tests.util import real


def test_kept_in_the_file(tmp_path: Path) -> None:
    """STO-1: an added entry is there for the next store on the same file."""
    path, entry = str(tmp_path / "t"), Entry("2026-01-02", 350, "food", "a, \"b\"")
    real("store")(path).add(entry)
    assert real("store")(path).month("2026-01") == [entry]


def test_no_cents(tmp_path: Path) -> None:
    """STO-2: an entry of no cents is refused."""
    with pytest.raises(ValueError):
        real("store")(str(tmp_path / "t")).add(Entry("2026-01-02", 0, "food", ""))


def test_month_in_order(tmp_path: Path) -> None:
    """STO-3: a month comes in order of day and holds no other month."""
    store = real("store")(str(tmp_path / "t"))
    for day in ("2026-01-09", "2026-02-01", "2026-01-03"):
        store.add(Entry(day, 1, "food", ""))
    assert [e.day for e in store.month("2026-01")] == ["2026-01-03", "2026-01-09"]
