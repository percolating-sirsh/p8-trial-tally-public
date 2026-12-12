"""Fake Cli."""


class FakeCli:
    """Accepts anything."""

    def run(self, argv: list[str]) -> tuple[int, str]:
        """Always fine."""
        return 0, " ".join(argv)
