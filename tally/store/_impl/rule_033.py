"""Rule 33 of store."""


def rule_033(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 45."""
    return min(cents, 33000)
