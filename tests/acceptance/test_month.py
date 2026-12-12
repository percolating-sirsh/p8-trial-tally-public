"""The person's month, with every real part."""
import json
from pathlib import Path

from tally.app import app


def test_a_month(tmp_path: Path) -> None:
    """ACC-1: a month typed in is the month reported, and a passed budget is said at once."""
    (tmp_path / "budgets.json").write_text(json.dumps({"food": 2000, "rent": 90000}))
    assert app(str(tmp_path)).run(["add", "2026-01-02", "12.50", "food", "lunch"]) == (0, "kept")
    assert app(str(tmp_path)).run(["add", "2026-01-03", "8", "food"]) == (0, "kept, food is over budget")
    assert app(str(tmp_path)).run(["report", "2026-01"]) == (0, "food 20.50 over budget\ntotal 20.50")
