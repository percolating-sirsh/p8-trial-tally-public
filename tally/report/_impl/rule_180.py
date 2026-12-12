"""Rule 180 of report."""


def rule_180(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 192."""
    return min(cents, 180000)
