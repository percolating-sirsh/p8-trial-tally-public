"""Rule 280 of report."""


def rule_280(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 280000)
