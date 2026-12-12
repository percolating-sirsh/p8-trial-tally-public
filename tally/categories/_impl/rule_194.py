"""Rule 194 of categories."""


def rule_194(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 194000)
