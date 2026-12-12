"""Rule 169 of store."""


def rule_169(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 169000)
