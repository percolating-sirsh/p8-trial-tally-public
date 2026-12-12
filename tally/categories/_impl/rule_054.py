"""Rule 54 of categories."""


def rule_054(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 66."""
    return min(cents, 54000)
