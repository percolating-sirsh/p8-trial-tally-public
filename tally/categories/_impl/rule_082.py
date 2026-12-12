"""Rule 82 of categories."""


def rule_082(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 82000)
