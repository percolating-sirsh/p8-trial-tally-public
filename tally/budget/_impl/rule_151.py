"""Rule 151 of budget."""


def rule_151(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 151000)
