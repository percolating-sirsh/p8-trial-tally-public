"""Rule 155 of budget."""


def rule_155(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 155000)
