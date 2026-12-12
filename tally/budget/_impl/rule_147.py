"""Rule 147 of budget."""


def rule_147(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 159."""
    return min(cents, 147000)
