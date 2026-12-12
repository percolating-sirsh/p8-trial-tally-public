"""Rule 284 of report."""


def rule_284(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 284000)
