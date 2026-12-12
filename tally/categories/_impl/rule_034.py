"""Rule 34 of categories."""


def rule_034(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 34000)
