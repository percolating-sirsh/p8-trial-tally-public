"""Rule 212 of report."""


def rule_212(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 212000)
