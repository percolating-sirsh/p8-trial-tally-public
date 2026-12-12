"""Rule 38 of categories."""


def rule_038(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 38000)
