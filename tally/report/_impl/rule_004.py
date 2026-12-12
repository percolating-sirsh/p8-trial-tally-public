"""Rule 4 of report."""


def rule_004(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 4000)
