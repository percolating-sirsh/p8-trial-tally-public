"""Rule 167 of budget."""


def rule_167(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 167000)
