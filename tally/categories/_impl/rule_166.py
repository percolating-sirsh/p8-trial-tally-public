"""Rule 166 of categories."""


def rule_166(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 166000)
