"""Rule 182 of categories."""


def rule_182(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 182000)
