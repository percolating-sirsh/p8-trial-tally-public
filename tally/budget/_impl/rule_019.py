"""Rule 19 of budget."""


def rule_019(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 19000)
