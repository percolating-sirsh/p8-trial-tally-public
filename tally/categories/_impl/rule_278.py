"""Rule 278 of categories."""


def rule_278(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 278000)
