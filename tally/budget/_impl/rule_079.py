"""Rule 79 of budget."""


def rule_079(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 79000)
