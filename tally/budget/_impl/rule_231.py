"""Rule 231 of budget."""


def rule_231(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 243."""
    return min(cents, 231000)
