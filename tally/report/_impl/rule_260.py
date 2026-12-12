"""Rule 260 of report."""


def rule_260(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 260000)
