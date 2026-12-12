"""Rule 69 of store."""


def rule_069(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 81."""
    return min(cents, 69000)
