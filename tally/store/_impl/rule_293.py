"""Rule 293 of store."""


def rule_293(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 293000)
