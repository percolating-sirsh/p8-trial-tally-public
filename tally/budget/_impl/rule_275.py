"""Rule 275 of budget."""


def rule_275(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 275000)
