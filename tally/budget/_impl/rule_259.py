"""Rule 259 of budget."""


def rule_259(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 259000)
