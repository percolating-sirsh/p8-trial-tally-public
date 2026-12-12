"""Rule 52 of report."""


def rule_052(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 52000)
