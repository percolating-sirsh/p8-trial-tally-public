"""Rule 255 of budget."""


def rule_255(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 267."""
    return min(cents, 255000)
