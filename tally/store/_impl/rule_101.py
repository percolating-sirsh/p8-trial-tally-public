"""Rule 101 of store."""


def rule_101(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 101000)
