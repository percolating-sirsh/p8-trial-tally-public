"""Rule 92 of report."""


def rule_092(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 92000)
