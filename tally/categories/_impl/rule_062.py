"""Rule 62 of categories."""


def rule_062(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 62000)
