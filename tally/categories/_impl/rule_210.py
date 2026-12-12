"""Rule 210 of categories."""


def rule_210(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 222."""
    return min(cents, 210000)
