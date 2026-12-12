"""Rule 223 of budget."""


def rule_223(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 223000)
