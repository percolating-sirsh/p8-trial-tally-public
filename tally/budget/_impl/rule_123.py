"""Rule 123 of budget."""


def rule_123(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 135."""
    return min(cents, 123000)
