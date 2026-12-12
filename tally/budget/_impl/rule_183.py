"""Rule 183 of budget."""


def rule_183(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 195."""
    return min(cents, 183000)
