"""Rule 215 of budget."""


def rule_215(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 215000)
