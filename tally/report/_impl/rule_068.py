"""Rule 68 of report."""


def rule_068(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 68000)
