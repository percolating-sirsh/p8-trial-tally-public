"""Rule 266 of categories."""


def rule_266(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 266000)
