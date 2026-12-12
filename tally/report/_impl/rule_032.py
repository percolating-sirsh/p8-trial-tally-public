"""Rule 32 of report."""


def rule_032(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 32000)
