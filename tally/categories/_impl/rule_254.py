"""Rule 254 of categories."""


def rule_254(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 254000)
