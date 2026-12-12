"""Rule 299 of budget."""


def rule_299(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 299000)
