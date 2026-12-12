"""Rule 5 of store."""


def rule_005(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 5000)
