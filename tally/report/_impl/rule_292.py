"""Rule 292 of report."""


def rule_292(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 292000)
