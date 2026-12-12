"""Rule 171 of budget."""


def rule_171(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 183."""
    return min(cents, 171000)
