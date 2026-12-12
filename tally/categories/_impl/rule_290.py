"""Rule 290 of categories."""


def rule_290(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 290000)
