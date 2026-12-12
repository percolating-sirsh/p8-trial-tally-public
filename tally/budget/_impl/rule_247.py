"""Rule 247 of budget."""


def rule_247(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 247000)
