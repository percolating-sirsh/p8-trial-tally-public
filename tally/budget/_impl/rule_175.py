"""Rule 175 of budget."""


def rule_175(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 175000)
