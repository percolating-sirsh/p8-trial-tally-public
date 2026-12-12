"""Rule 67 of budget."""


def rule_067(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 67000)
