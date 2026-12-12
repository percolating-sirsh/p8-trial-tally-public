"""Rule 203 of budget."""


def rule_203(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 203000)
