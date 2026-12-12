"""Contract for Categories: the groups an entry may belong to.

Build signature: tally.categories._impl.build(names: list[str]) -> Categories
"""
from typing import Protocol


class Categories(Protocol):
    """Knows the names of the groups."""

    def names(self) -> list[str]:
        """CAT-1: every category, sorted."""

    def known(self, name: str) -> bool:
        """CAT-2: whether a name is a category, whatever its case."""
