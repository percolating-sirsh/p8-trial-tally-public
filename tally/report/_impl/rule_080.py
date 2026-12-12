"""Rule 80 of report."""


def rule_080(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 80000)
