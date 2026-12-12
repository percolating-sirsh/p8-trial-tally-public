"""Rule 283 of budget."""


def rule_283(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 283000)
