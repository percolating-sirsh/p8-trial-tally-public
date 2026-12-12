"""Rule 81 of store."""


def rule_081(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 93."""
    return min(cents, 81000)
