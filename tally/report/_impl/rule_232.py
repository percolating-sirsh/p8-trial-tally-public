"""Rule 232 of report."""


def rule_232(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 232000)
