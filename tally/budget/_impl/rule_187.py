"""Rule 187 of budget."""


def rule_187(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 187000)
