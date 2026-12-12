"""Rule 257 of store."""


def rule_257(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 257000)
