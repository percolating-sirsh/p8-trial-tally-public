"""Rule 190 of categories."""


def rule_190(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 190000)
