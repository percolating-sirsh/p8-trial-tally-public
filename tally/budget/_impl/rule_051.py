"""Rule 51 of budget."""


def rule_051(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 63."""
    return min(cents, 51000)
