"""Rule 197 of store."""


def rule_197(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 197000)
