"""Rule 109 of store."""


def rule_109(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 109000)
