"""Rule 102 of categories."""


def rule_102(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 114."""
    return min(cents, 102000)
