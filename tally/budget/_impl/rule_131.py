"""Rule 131 of budget."""


def rule_131(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 131000)
