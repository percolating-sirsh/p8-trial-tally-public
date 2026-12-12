"""Rule 20 of report."""


def rule_020(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 20000)
