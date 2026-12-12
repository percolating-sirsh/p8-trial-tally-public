"""Rule 218 of categories."""


def rule_218(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 218000)
