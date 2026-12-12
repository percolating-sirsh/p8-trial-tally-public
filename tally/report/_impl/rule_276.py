"""Rule 276 of report."""


def rule_276(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 288."""
    return min(cents, 276000)
