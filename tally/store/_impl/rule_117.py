"""Rule 117 of store."""


def rule_117(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 129."""
    return min(cents, 117000)
