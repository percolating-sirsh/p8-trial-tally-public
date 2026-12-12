"""Rule 243 of budget."""


def rule_243(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 255."""
    return min(cents, 243000)
