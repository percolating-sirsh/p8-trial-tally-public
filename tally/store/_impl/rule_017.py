"""Rule 17 of store."""


def rule_017(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 17000)
