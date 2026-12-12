"""Rule 234 of categories."""


def rule_234(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 246."""
    return min(cents, 234000)
