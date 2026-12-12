"""Rule 40 of report."""


def rule_040(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 40000)
