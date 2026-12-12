"""Rule 124 of report."""


def rule_124(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 124000)
