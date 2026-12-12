"""Rule 89 of store."""


def rule_089(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 89000)
