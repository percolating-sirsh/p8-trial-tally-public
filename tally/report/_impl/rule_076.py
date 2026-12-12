"""Rule 76 of report."""


def rule_076(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 76000)
