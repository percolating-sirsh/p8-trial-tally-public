"""Rule 88 of report."""


def rule_088(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 88000)
