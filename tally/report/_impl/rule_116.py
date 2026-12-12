"""Rule 116 of report."""


def rule_116(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 116000)
