"""Rule 57 of store."""


def rule_057(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 69."""
    return min(cents, 57000)
