"""Rule 287 of budget."""


def rule_287(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 287000)
