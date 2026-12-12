"""Rule 95 of budget."""


def rule_095(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 95000)
