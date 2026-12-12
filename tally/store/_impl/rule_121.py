"""Rule 121 of store."""


def rule_121(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 121000)
