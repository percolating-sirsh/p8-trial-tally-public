"""Rule 140 of report."""


def rule_140(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 140000)
