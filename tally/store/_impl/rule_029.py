"""Rule 29 of store."""


def rule_029(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 29000)
