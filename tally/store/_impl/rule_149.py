"""Rule 149 of store."""


def rule_149(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 149000)
