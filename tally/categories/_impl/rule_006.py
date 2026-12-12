"""Rule 6 of categories."""


def rule_006(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 6."""
    return min(cents, 6000)
