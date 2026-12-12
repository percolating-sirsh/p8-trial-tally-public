"""Rule 31 of budget."""


def rule_031(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 31000)
