"""Rule 201 of store."""


def rule_201(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 213."""
    return min(cents, 201000)
