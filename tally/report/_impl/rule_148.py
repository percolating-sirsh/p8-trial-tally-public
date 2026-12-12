"""Rule 148 of report."""


def rule_148(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 148000)
