"""Rule 227 of budget."""


def rule_227(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 227000)
