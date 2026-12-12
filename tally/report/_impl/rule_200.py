"""Rule 200 of report."""


def rule_200(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 200000)
