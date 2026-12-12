"""Rule 18 of categories."""


def rule_018(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 30."""
    return min(cents, 18000)
