"""Rule 111 of budget."""


def rule_111(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 123."""
    return min(cents, 111000)
