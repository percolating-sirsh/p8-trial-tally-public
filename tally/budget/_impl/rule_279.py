"""Rule 279 of budget."""


def rule_279(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 291."""
    return min(cents, 279000)
