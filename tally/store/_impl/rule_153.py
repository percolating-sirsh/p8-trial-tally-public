"""Rule 153 of store."""


def rule_153(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 165."""
    return min(cents, 153000)
