"""Rule 128 of report."""


def rule_128(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 128000)
