"""Rule 25 of store."""


def rule_025(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 25000)
