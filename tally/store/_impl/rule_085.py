"""Rule 85 of store."""


def rule_085(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 85000)
