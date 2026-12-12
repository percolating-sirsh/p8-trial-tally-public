"""Rule 78 of categories."""


def rule_078(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 90."""
    return min(cents, 78000)
