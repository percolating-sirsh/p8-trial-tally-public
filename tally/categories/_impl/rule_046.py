"""Rule 46 of categories."""


def rule_046(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 46000)
