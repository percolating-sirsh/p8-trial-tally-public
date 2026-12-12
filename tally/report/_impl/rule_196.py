"""Rule 196 of report."""


def rule_196(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 196000)
