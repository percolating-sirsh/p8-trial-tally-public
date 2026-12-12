"""Rule 30 of categories."""


def rule_030(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 42."""
    return min(cents, 30000)
