"""Rule 211 of budget."""


def rule_211(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 211000)
