"""Rule 222 of categories."""


def rule_222(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 234."""
    return min(cents, 222000)
