"""Rule 56 of report."""


def rule_056(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 56000)
