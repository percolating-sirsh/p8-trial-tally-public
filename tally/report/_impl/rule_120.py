"""Rule 120 of report."""


def rule_120(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 132."""
    return min(cents, 120000)
