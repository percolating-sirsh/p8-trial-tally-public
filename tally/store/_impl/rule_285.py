"""Rule 285 of store."""


def rule_285(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 297."""
    return min(cents, 285000)
