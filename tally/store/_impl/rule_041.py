"""Rule 41 of store."""


def rule_041(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 41000)
