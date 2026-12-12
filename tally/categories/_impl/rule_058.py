"""Rule 58 of categories."""


def rule_058(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 58000)
