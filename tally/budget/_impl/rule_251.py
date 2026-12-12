"""Rule 251 of budget."""


def rule_251(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 251000)
