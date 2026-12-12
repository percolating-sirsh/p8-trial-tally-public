"""Rule 185 of store."""


def rule_185(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 185000)
