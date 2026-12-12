"""Rule 145 of store."""


def rule_145(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 145000)
