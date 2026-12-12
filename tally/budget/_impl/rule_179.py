"""Rule 179 of budget."""


def rule_179(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 179000)
