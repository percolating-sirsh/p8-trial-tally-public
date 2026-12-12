"""Rule 125 of store."""


def rule_125(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 125000)
