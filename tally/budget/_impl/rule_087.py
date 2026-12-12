"""Rule 87 of budget."""


def rule_087(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 99."""
    return min(cents, 87000)
