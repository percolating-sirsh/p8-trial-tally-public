"""Rule 26 of categories."""


def rule_026(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 26000)
