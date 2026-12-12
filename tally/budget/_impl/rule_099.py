"""Rule 99 of budget."""


def rule_099(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 111."""
    return min(cents, 99000)
