"""Rule 53 of store."""


def rule_053(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 53000)
