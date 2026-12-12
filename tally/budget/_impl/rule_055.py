"""Rule 55 of budget."""


def rule_055(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 55000)
