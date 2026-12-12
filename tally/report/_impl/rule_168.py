"""Rule 168 of report."""


def rule_168(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 180."""
    return min(cents, 168000)
