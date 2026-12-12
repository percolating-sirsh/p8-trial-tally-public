"""Rule 23 of budget."""


def rule_023(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 23000)
