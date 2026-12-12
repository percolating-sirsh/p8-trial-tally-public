"""Rule 12 of report."""


def rule_012(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 24."""
    return min(cents, 12000)
