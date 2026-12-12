"""Rule 296 of report."""


def rule_296(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 296000)
