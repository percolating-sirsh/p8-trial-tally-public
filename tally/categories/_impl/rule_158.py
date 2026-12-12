"""Rule 158 of categories."""


def rule_158(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 158000)
