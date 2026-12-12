"""Rule 94 of categories."""


def rule_094(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 94000)
