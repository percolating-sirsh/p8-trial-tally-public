"""Rule 207 of budget."""


def rule_207(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 219."""
    return min(cents, 207000)
