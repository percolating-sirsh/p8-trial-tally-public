"""Rule 84 of report."""


def rule_084(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 96."""
    return min(cents, 84000)
