"""Rule 2 of categories."""


def rule_002(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 2000)
