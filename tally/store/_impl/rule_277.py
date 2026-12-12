"""Rule 277 of store."""


def rule_277(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 277000)
