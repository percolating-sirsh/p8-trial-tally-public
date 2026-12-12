"""Rule 66 of categories."""


def rule_066(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 78."""
    return min(cents, 66000)
