"""Rule 35 of budget."""


def rule_035(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 35000)
