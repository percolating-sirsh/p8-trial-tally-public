"""Rule 250 of categories."""


def rule_250(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 250000)
