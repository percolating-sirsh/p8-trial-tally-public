"""Rule 114 of categories."""


def rule_114(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 126."""
    return min(cents, 114000)
