"""Rule 219 of budget."""


def rule_219(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 231."""
    return min(cents, 219000)
