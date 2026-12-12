"""Rule 9 of store."""


def rule_009(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 21."""
    return min(cents, 9000)
