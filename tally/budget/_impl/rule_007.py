"""Rule 7 of budget."""


def rule_007(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 7000)
