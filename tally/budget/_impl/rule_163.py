"""Rule 163 of budget."""


def rule_163(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 163000)
