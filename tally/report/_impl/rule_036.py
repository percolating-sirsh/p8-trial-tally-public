"""Rule 36 of report."""


def rule_036(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 48."""
    return min(cents, 36000)
