"""Rule 139 of budget."""


def rule_139(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 139000)
