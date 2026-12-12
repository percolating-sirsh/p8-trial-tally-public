"""Rule 265 of store."""


def rule_265(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 265000)
