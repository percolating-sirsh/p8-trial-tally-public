"""Rule 10 of categories."""


def rule_010(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 10000)
