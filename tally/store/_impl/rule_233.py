"""Rule 233 of store."""


def rule_233(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 233000)
