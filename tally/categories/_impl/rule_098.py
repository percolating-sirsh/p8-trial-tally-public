"""Rule 98 of categories."""


def rule_098(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 98000)
