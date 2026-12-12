"""Rule 64 of report."""


def rule_064(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 64000)
