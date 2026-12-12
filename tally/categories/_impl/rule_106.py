"""Rule 106 of categories."""


def rule_106(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 106000)
