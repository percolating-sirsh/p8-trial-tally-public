"""Rule 192 of report."""


def rule_192(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 204."""
    return min(cents, 192000)
