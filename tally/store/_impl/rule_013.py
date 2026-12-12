"""Rule 13 of store."""


def rule_013(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 13000)
