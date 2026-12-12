"""Rule 47 of budget."""


def rule_047(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 47000)
