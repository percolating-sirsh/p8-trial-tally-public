"""Rule 271 of budget."""


def rule_271(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 271000)
