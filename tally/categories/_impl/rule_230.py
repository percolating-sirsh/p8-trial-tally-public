"""Rule 230 of categories."""


def rule_230(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 230000)
