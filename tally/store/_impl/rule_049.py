"""Rule 49 of store."""


def rule_049(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 49000)
