"""Rule 22 of categories."""


def rule_022(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 22000)
