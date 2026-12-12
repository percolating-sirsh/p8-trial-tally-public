"""Rule 129 of store."""


def rule_129(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 141."""
    return min(cents, 129000)
