"""Rule 115 of budget."""


def rule_115(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 115000)
