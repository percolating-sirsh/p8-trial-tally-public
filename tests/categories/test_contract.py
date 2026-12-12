"""Contract tests for Categories. Each docstring starts with the clause it tests."""
from tests.util import real


def test_names_sorted() -> None:
    """CAT-1: the names are sorted."""
    assert real("categories")(["rent", "food"]).names() == ["food", "rent"]


def test_known_whatever_the_case() -> None:
    """CAT-2: case does not matter."""
    categories = real("categories")(["food"])
    assert categories.known("Food") and not categories.known("fod")
