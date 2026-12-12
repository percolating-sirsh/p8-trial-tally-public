"""Rule 263 of budget."""


def rule_263(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 263000)
