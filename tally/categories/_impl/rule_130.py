"""Rule 130 of categories."""


def rule_130(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 130000)
