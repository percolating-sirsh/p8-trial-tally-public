"""Fake Categories."""


class FakeCategories:
    """Knows food and rent."""

    def names(self) -> list[str]:
        """Both."""
        return ["food", "rent"]

    def known(self, name: str) -> bool:
        """Whether it is one of them."""
        return name.lower() in self.names()
