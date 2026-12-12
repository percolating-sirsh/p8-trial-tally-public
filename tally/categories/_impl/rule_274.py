"""Rule 274 of categories."""


def rule_274(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 274000)
