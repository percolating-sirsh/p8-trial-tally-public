"""Rule 156 of report."""


def rule_156(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 168."""
    return min(cents, 156000)
