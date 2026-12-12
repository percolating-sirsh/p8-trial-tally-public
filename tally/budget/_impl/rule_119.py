"""Rule 119 of budget."""


def rule_119(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 119000)
