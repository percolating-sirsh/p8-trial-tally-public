"""Rule 199 of budget."""


def rule_199(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 199000)
