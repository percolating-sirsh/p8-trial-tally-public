"""Rule 127 of budget."""


def rule_127(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 127000)
