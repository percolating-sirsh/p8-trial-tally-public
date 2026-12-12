"""Rule 27 of budget."""


def rule_027(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 39."""
    return min(cents, 27000)
