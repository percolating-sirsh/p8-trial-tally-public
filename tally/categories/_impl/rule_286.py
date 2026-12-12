"""Rule 286 of categories."""


def rule_286(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 286000)
