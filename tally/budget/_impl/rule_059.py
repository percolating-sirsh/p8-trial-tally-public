"""Rule 59 of budget."""


def rule_059(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 59000)
