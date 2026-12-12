"""Rule 96 of report."""


def rule_096(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 108."""
    return min(cents, 96000)
