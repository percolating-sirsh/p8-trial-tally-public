"""Rule 239 of budget."""


def rule_239(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 239000)
