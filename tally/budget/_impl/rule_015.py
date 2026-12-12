"""Rule 15 of budget."""


def rule_015(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 27."""
    return min(cents, 15000)
