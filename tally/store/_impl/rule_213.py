"""Rule 213 of store."""


def rule_213(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 225."""
    return min(cents, 213000)
