"""Rule 70 of categories."""


def rule_070(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 70000)
