"""Rule 112 of report."""


def rule_112(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 112000)
