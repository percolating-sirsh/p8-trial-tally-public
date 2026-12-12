"""Categories: a fixed list of names."""
from tally.categories.interface import Categories


class NamedCategories:
    """Holds the names in lower case."""

    def __init__(self, names: list[str]) -> None:
        self.held = sorted({name.lower() for name in names})

    def names(self) -> list[str]:
        """Every name, sorted."""
        return list(self.held)

    def known(self, name: str) -> bool:
        """Whether the name is held."""
        return name.lower() in self.held


def build(names: list[str]) -> Categories:
    """The categories with these names."""
    return NamedCategories(names)
