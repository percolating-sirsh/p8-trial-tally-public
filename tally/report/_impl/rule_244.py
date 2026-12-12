"""Rule 244 of report."""


def rule_244(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 244000)
