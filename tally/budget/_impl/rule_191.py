"""Rule 191 of budget."""


def rule_191(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 191000)
