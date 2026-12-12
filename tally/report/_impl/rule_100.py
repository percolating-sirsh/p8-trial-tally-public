"""Rule 100 of report."""


def rule_100(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 100000)
