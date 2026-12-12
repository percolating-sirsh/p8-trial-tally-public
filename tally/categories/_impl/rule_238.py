"""Rule 238 of categories."""


def rule_238(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 238000)
