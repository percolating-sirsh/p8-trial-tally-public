"""Rule 39 of budget."""


def rule_039(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 51."""
    return min(cents, 39000)
