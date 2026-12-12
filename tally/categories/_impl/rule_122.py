"""Rule 122 of categories."""


def rule_122(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 122000)
