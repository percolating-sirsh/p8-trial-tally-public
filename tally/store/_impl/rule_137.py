"""Rule 137 of store."""


def rule_137(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 137000)
