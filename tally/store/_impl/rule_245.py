"""Rule 245 of store."""


def rule_245(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 245000)
