"""Rule 160 of report."""


def rule_160(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 160000)
