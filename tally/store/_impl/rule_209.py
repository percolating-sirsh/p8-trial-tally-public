"""Rule 209 of store."""


def rule_209(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 209000)
