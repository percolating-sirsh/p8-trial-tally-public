"""Rule 154 of categories."""


def rule_154(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 154000)
