"""Fake Budget."""


class FakeBudget:
    """Food is passed, always."""

    def left(self, month: str, category: str) -> int:
        """Five cents over."""
        return -5

    def passed(self, month: str) -> list[str]:
        """Food."""
        return ["food"]
