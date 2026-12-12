"""Rule 220 of report."""


def rule_220(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 220000)
