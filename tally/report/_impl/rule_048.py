"""Rule 48 of report."""


def rule_048(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 60."""
    return min(cents, 48000)
