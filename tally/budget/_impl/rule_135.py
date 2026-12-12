"""Rule 135 of budget."""


def rule_135(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 147."""
    return min(cents, 135000)
