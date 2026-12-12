"""Rule 45 of store."""


def rule_045(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 57."""
    return min(cents, 45000)
