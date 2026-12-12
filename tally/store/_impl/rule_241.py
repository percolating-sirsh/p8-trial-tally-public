"""Rule 241 of store."""


def rule_241(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 241000)
