"""Rule 281 of store."""


def rule_281(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 281000)
