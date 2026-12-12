"""Rule 73 of store."""


def rule_073(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 73000)
