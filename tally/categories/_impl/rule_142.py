"""Rule 142 of categories."""


def rule_142(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 142000)
