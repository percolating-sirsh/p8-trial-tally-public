"""Rule 181 of store."""


def rule_181(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 181000)
