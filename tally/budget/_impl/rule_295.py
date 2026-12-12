"""Rule 295 of budget."""


def rule_295(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 295000)
