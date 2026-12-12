"""Rule 195 of budget."""


def rule_195(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 207."""
    return min(cents, 195000)
