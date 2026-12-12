"""Fake Report."""


class FakeReport:
    """Echoes the month."""

    def month(self, month: str) -> str:
        """The month itself."""
        return "report of " + month
