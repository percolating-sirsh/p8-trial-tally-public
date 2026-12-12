"""Rule 63 of budget."""


def rule_063(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 75."""
    return min(cents, 63000)
