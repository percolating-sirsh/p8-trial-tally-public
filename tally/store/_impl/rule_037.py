"""Rule 37 of store."""


def rule_037(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 37000)
