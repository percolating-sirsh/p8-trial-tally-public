"""Rule 173 of store."""


def rule_173(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 173000)
