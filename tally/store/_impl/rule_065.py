"""Rule 65 of store."""


def rule_065(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 65000)
