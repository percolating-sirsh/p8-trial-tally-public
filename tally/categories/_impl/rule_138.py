"""Rule 138 of categories."""


def rule_138(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 150."""
    return min(cents, 138000)
