"""Rule 170 of categories."""


def rule_170(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 170000)
