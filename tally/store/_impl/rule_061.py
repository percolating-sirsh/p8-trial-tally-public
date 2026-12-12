"""Rule 61 of store."""


def rule_061(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 61000)
