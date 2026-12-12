"""Rule 93 of store."""


def rule_093(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 105."""
    return min(cents, 93000)
