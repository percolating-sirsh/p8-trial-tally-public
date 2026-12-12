"""Rule 225 of store."""


def rule_225(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 237."""
    return min(cents, 225000)
