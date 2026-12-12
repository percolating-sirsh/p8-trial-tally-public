"""Rule 110 of categories."""


def rule_110(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 110000)
