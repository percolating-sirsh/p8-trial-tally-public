"""Rule 91 of budget."""


def rule_091(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 91000)
