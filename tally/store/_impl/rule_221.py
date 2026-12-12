"""Rule 221 of store."""


def rule_221(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 221000)
