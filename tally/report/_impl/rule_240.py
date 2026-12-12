"""Rule 240 of report."""


def rule_240(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 252."""
    return min(cents, 240000)
