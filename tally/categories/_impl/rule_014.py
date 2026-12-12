"""Rule 14 of categories."""


def rule_014(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 14000)
