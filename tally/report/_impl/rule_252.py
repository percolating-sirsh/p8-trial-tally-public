"""Rule 252 of report."""


def rule_252(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 264."""
    return min(cents, 252000)
