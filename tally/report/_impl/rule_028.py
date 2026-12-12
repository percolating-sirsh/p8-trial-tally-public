"""Rule 28 of report."""


def rule_028(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 28000)
