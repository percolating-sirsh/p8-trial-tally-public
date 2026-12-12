"""Rule 268 of report."""


def rule_268(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 268000)
