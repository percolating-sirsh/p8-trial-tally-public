"""Rule 83 of budget."""


def rule_083(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 83000)
