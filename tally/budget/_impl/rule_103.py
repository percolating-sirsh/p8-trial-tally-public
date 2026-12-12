"""Rule 103 of budget."""


def rule_103(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 103000)
