"""Rule 21 of store."""


def rule_021(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 33."""
    return min(cents, 21000)
