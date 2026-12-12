"""Rule 43 of budget."""


def rule_043(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 43000)
