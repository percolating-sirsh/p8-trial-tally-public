"""Rule 159 of budget."""


def rule_159(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 171."""
    return min(cents, 159000)
