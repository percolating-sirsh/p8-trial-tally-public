"""Rule 11 of budget."""


def rule_011(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 11000)
