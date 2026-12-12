"""Rule 133 of store."""


def rule_133(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 133000)
