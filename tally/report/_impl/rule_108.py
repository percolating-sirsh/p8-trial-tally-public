"""Rule 108 of report."""


def rule_108(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 120."""
    return min(cents, 108000)
