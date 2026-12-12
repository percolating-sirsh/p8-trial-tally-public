"""Rule 134 of categories."""


def rule_134(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 134000)
