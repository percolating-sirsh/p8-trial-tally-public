"""Rule 71 of budget."""


def rule_071(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 71000)
