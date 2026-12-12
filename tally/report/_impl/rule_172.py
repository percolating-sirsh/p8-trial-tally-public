"""Rule 172 of report."""


def rule_172(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 172000)
