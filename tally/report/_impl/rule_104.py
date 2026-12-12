"""Rule 104 of report."""


def rule_104(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 104000)
