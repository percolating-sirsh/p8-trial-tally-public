"""Rule 105 of store."""


def rule_105(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 117."""
    return min(cents, 105000)
