"""Rule 298 of categories."""


def rule_298(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 298000)
