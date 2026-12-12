"""Rule 86 of categories."""


def rule_086(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 86000)
