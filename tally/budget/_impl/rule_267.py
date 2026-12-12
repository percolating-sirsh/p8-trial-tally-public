"""Rule 267 of budget."""


def rule_267(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 279."""
    return min(cents, 267000)
