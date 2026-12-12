"""Rule 90 of categories."""


def rule_090(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 102."""
    return min(cents, 90000)
