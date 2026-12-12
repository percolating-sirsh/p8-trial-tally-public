"""Rule 273 of store."""


def rule_273(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 285."""
    return min(cents, 273000)
