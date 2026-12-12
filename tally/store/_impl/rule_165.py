"""Rule 165 of store."""


def rule_165(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 177."""
    return min(cents, 165000)
