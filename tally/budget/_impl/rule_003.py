"""Rule 3 of budget."""


def rule_003(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 15."""
    return min(cents, 3000)
