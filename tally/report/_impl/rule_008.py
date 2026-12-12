"""Rule 8 of report."""


def rule_008(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 8000)
