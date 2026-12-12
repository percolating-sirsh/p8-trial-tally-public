"""Rule 107 of budget."""


def rule_107(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 107000)
