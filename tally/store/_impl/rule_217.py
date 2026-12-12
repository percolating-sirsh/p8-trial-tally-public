"""Rule 217 of store."""


def rule_217(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 217000)
