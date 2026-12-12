"""Rule 60 of report."""


def rule_060(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 72."""
    return min(cents, 60000)
