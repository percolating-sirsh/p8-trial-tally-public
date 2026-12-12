"""Rule 237 of store."""


def rule_237(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 249."""
    return min(cents, 237000)
