"""Rule 289 of store."""


def rule_289(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 289000)
