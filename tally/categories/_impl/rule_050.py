"""Rule 50 of categories."""


def rule_050(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 50000)
