"""Rule 205 of store."""


def rule_205(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 205000)
