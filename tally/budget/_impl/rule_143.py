"""Rule 143 of budget."""


def rule_143(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 143000)
