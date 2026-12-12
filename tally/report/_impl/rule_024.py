"""Rule 24 of report."""


def rule_024(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 36."""
    return min(cents, 24000)
