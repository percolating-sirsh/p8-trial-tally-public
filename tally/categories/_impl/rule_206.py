"""Rule 206 of categories."""


def rule_206(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 206000)
