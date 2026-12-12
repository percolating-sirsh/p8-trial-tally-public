"""Rule 75 of budget."""


def rule_075(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 87."""
    return min(cents, 75000)
