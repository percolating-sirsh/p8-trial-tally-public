"""Rule 261 of store."""


def rule_261(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 273."""
    return min(cents, 261000)
