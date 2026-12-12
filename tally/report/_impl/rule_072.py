"""Rule 72 of report."""


def rule_072(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 84."""
    return min(cents, 72000)
