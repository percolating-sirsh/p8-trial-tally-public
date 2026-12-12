"""Rule 1 of store."""


def rule_001(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 1000)
