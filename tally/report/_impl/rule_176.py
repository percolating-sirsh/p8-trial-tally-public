"""Rule 176 of report."""


def rule_176(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 176000)
