"""Rule 146 of categories."""


def rule_146(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 146000)
