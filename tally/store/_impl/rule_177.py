"""Rule 177 of store."""


def rule_177(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 189."""
    return min(cents, 177000)
