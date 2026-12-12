"""Rule 141 of store."""


def rule_141(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 153."""
    return min(cents, 141000)
