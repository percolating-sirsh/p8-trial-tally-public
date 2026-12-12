"""Rule 189 of store."""


def rule_189(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 201."""
    return min(cents, 189000)
