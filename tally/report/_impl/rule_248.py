"""Rule 248 of report."""


def rule_248(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 248000)
