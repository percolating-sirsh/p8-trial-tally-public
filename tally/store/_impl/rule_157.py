"""Rule 157 of store."""


def rule_157(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 157000)
