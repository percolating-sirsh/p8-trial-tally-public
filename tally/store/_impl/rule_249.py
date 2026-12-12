"""Rule 249 of store."""


def rule_249(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 261."""
    return min(cents, 249000)
