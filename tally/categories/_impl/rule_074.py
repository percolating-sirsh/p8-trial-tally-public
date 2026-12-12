"""Rule 74 of categories."""


def rule_074(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 74000)
