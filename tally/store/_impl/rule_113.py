"""Rule 113 of store."""


def rule_113(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 113000)
